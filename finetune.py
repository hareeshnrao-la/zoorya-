# ─────────────────────────────────────────────────────────────────────
# Zoorya Fine-tuning Script
# Run this in Google Colab (free GPU) or locally if you have a GPU
#
# Steps:
# 1. Upload this file + finetune_openai.jsonl to Colab
# 2. Run: pip install -r requirements_finetune.txt
# 3. Run this script
# 4. Download the output folder and put it in your project
# ─────────────────────────────────────────────────────────────────────

import json
from datasets import Dataset
from transformers import AutoTokenizer, AutoModelForCausalLM, TrainingArguments
from peft import LoraConfig, get_peft_model
from trl import SFTTrainer

# ─── Config ──────────────────────────────────────────────────────────
BASE_MODEL   = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"  # free, small, fast to train
OUTPUT_DIR   = "./zoorya-finetuned"
DATA_FILE    = "finetune_openai.jsonl"
MAX_SAMPLES  = 2000   # use 2k samples for Colab free tier (less time/memory)
MAX_SEQ_LEN  = 512

# ─── Load dataset ────────────────────────────────────────────────────
def load_jsonl(path, max_samples):
    records = []
    with open(path) as f:
        for i, line in enumerate(f):
            if i >= max_samples:
                break
            item = json.loads(line)
            # Convert messages to a single training string
            messages = item["messages"]
            text = ""
            for msg in messages:
                role = msg["role"].upper()
                text += f"<|{role}|>\n{msg['content']}\n"
            records.append({"text": text})
    return Dataset.from_list(records)

dataset = load_jsonl(DATA_FILE, MAX_SAMPLES)
print(f"Loaded {len(dataset)} training samples")

# ─── Load model + tokenizer ──────────────────────────────────────────
print(f"Loading base model: {BASE_MODEL}")
tokenizer = AutoTokenizer.from_pretrained(BASE_MODEL)
tokenizer.pad_token = tokenizer.eos_token

model = AutoModelForCausalLM.from_pretrained(
    BASE_MODEL,
    device_map="auto",       # uses GPU if available
    load_in_4bit=True,       # 4-bit quantization — fits in free Colab GPU
)

# ─── LoRA config (efficient fine-tuning) ─────────────────────────────
lora_config = LoraConfig(
    r=16,
    lora_alpha=32,
    target_modules=["q_proj", "v_proj"],
    lora_dropout=0.05,
    bias="none",
    task_type="CAUSAL_LM",
)
model = get_peft_model(model, lora_config)
model.print_trainable_parameters()

# ─── Training args ───────────────────────────────────────────────────
training_args = TrainingArguments(
    output_dir=OUTPUT_DIR,
    num_train_epochs=2,
    per_device_train_batch_size=4,
    gradient_accumulation_steps=4,
    learning_rate=2e-4,
    fp16=True,
    logging_steps=50,
    save_steps=200,
    save_total_limit=1,
    report_to="none",
)

# ─── Train ───────────────────────────────────────────────────────────
trainer = SFTTrainer(
    model=model,
    train_dataset=dataset,
    args=training_args,
    dataset_text_field="text",
    max_seq_length=MAX_SEQ_LEN,
)

print("Starting training...")
trainer.train()
trainer.save_model(OUTPUT_DIR)
tokenizer.save_pretrained(OUTPUT_DIR)
print(f"✅ Done! Model saved to {OUTPUT_DIR}")
print("Upload the folder to Hugging Face Hub or use it locally.")
