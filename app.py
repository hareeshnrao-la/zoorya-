from fastapi import FastAPI, Form
from fastapi.middleware.cors import CORSMiddleware
from typing import List
import json
import os
import google.generativeai as genai

app = FastAPI()

# ─── AI model setup ──────────────────────────────────────────────────
# Priority: 1) Hugging Face hosted model  2) Local fine-tuned  3) Gemini  4) Error

HF_MODEL_ID  = os.environ.get("HF_MODEL_ID", "")   # e.g. "your-username/zoorya-finetuned"
HF_API_TOKEN = os.environ.get("HF_API_TOKEN", "")  # from huggingface.co/settings/tokens
LOCAL_MODEL_PATH = "./zoorya-finetuned"
USE_LOCAL = os.path.exists(LOCAL_MODEL_PATH)

if USE_LOCAL:
    print("Loading local fine-tuned model...")
    from transformers import AutoTokenizer, AutoModelForCausalLM
    import torch
    _tokenizer = AutoTokenizer.from_pretrained(LOCAL_MODEL_PATH)
    _local_model = AutoModelForCausalLM.from_pretrained(
        LOCAL_MODEL_PATH, device_map="auto"
    )
    print("✅ Local model loaded.")
    gemini_model = None
else:
    _tokenizer = None
    _local_model = None
    import google.generativeai as genai
    GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "")
    if GEMINI_API_KEY:
        genai.configure(api_key=GEMINI_API_KEY)
        gemini_model = genai.GenerativeModel("gemini-1.5-flash")
        print("✅ Using Gemini API.")
    else:
        gemini_model = None
        print("⚠️  No model configured. Set GEMINI_API_KEY or place fine-tuned model in ./zoorya-finetuned")

# Allow frontend to call the backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ─── File-based storage ──────────────────────────────────────────────
DATA_FILE = "zoorya_data.json"

def load_data() -> dict:
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return {"student_forms": [], "moods": [], "lessons": [], "doubts": [], "homework": []}

def save_data(data: dict):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)

# Load on startup
_db = load_data()
student_forms: List[dict] = _db["student_forms"]
moods:         List[dict] = _db["moods"]
lessons:       List[dict] = _db["lessons"]
doubts:        List[dict] = _db["doubts"]
homework_list: List[dict] = _db["homework"]

def persist():
    save_data({
        "student_forms": student_forms,
        "moods": moods,
        "lessons": lessons,
        "doubts": doubts,
        "homework": homework_list,
    })

# ─── Registration ────────────────────────────────────────────────────
@app.post("/save_student_form/")
async def save_student_form(
    name: str = Form(...),
    class_name: str = Form(...),
    section: str = Form(...),
    interested_topic: str = Form(...)
):
    entry = {"name": name, "class_name": class_name, "section": section, "interested_topic": interested_topic}
    student_forms.append(entry)
    persist()
    return {"message": "Student form saved!", "data": entry}

# ─── Mood ─────────────────────────────────────────────────────────────
@app.post("/select_mood/")
async def select_mood(mood: str = Form(...)):
    valid_moods = ["descriptive", "serious", "funny", "study", "creative"]
    if mood.lower() not in valid_moods:
        return {"error": "Invalid mood. Choose from: Descriptive, Serious, Funny, Study, Creative."}
    entry = {"mood": mood.lower()}
    moods.append(entry)
    persist()
    return {"message": f"Mood set to {mood}!", "data": entry}

# ─── Lessons ──────────────────────────────────────────────────────────
@app.post("/submit_lesson/")
async def submit_lesson(
    subject: str = Form(...),
    topic: str = Form(...),
    explanation: str = Form(...)
):
    entry = {"subject": subject, "topic": topic, "explanation": explanation}
    lessons.append(entry)
    persist()
    return {"message": "Lesson submitted!", "data": entry}

@app.get("/get_lessons/")
async def get_lessons():
    return {"lessons": lessons}

# ─── Doubts ───────────────────────────────────────────────────────────
@app.post("/add_doubt/")
async def add_doubt(
    student_name: str = Form(...),
    topic: str = Form(...),
    doubt: str = Form(...)
):
    entry = {"student_name": student_name, "topic": topic, "doubt": doubt}
    doubts.append(entry)
    persist()
    return {"message": "Doubt submitted!", "data": entry}

@app.get("/get_doubts/")
async def get_doubts():
    return {"doubts": doubts}

# ─── Homework ─────────────────────────────────────────────────────────
@app.post("/assign_homework/")
async def assign_homework(
    student_name: str = Form(...),
    subject: str = Form(...),
    topic: str = Form(...),
    homework_task: str = Form(...),
    due_date: str = Form(...)
):
    entry = {"student_name": student_name, "subject": subject, "topic": topic, "homework_task": homework_task, "due_date": due_date}
    homework_list.append(entry)
    persist()
    return {"message": "Homework assigned!", "data": entry}

@app.get("/get_homework/{student_name}")
async def get_homework(student_name: str):
    result = [h for h in homework_list if h["student_name"].lower() == student_name.lower()]
    if not result:
        return {"message": f"No homework found for {student_name}"}
    return {"student": student_name, "homework_list": result}

# ─── AI Generate ──────────────────────────────────────────────────────
MOOD_PROMPTS = {
    "descriptive": "You are Zoorya, an educational AI. Give a detailed, thorough explanation.",
    "serious":     "You are Zoorya, an educational AI. Be concise, factual, and professional.",
    "funny":       "You are Zoorya, an educational AI. Explain in a fun, humorous, and engaging way.",
    "study":       "You are Zoorya, an educational AI. Format your answer for exam preparation with key points.",
    "creative":    "You are Zoorya, an educational AI. Use creative analogies and storytelling to explain.",
}

@app.post("/generate/")
async def generate(question: str = Form(...), mood: str = Form("descriptive")):
    system_prompt = MOOD_PROMPTS.get(mood.lower(), MOOD_PROMPTS["descriptive"])
    full_prompt = f"{system_prompt}\n\nStudent question: {question}"

    # ── 1. Hugging Face Inference API (your fine-tuned model) ──
    if HF_MODEL_ID and HF_API_TOKEN:
        import httpx
        try:
            hf_url = f"https://api-inference.huggingface.co/models/{HF_MODEL_ID}"
            headers = {"Authorization": f"Bearer {HF_API_TOKEN}"}
            payload = {
                "inputs": full_prompt,
                "parameters": {"max_new_tokens": 300, "temperature": 0.7, "return_full_text": False}
            }
            async with httpx.AsyncClient(timeout=60) as client:
                res = await client.post(hf_url, headers=headers, json=payload)
                result = res.json()
                if isinstance(result, list) and result:
                    return {"answer": result[0].get("generated_text", "No response")}
                elif isinstance(result, dict) and "error" in result:
                    return {"error": result["error"]}
        except Exception as e:
            return {"error": str(e)}

    # ── 2. Local fine-tuned model ──
    if USE_LOCAL and _local_model:
        try:
            import torch
            prompt = f"<|SYSTEM|>\n{system_prompt}\n<|USER|>\n{question}\n<|ASSISTANT|>\n"
            inputs = _tokenizer(prompt, return_tensors="pt").to(_local_model.device)
            with torch.no_grad():
                outputs = _local_model.generate(
                    **inputs, max_new_tokens=300, do_sample=True, temperature=0.7
                )
            answer = _tokenizer.decode(outputs[0], skip_special_tokens=True)
            answer = answer.split("<|ASSISTANT|>")[-1].strip()
            return {"answer": answer}
        except Exception as e:
            return {"error": str(e)}

    # ── 3. Gemini fallback ──
    if gemini_model:
        try:
            response = gemini_model.generate_content(full_prompt)
            return {"answer": response.text}
        except Exception as e:
            return {"error": str(e)}

    return {"error": "No AI model configured. Set HF_MODEL_ID + HF_API_TOKEN, or GEMINI_API_KEY."}

# ─── Run ──────────────────────────────────────────────────────────────
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
