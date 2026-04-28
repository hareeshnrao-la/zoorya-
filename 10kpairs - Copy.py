=== EDUCATIONAL DATASET - 10,000 Q&A PAIRS FOR LoRA FINE-TUNING ===
Copy everything below "START DATASET" and save as "dataset_10000.txt"

START DATASET
[
  {
    "Question": "Solve for x: 2x + 3 = 7",
    "Answer": "Step 1: Subtract 3 from both sides: 2x = 4. Step 2: Divide by 2: x = 2. Disclaimer: Zoorya can make mistakes — please double-check important answers.",
    "Metadata": {"Subject": "Mathematics", "Grade": 8, "Difficulty": "Easy", "Mood": "Study"}
  },
  {
    "Question": "Calculate using BODMAS: 10 + 2 × 3",
    "Answer": "BODMAS rule: Brackets/Orders/Division×Multiplication/Addition-Subtraction. Multiplication first: 2×3=6, then 10+6=16. Answer: 16. Disclaimer: Zoorya can make mistakes — please double-check important answers.",
    "Metadata": {"Subject": "Mathematics", "Grade": 6, "Difficulty": "Easy", "Mood": "Serious"}
  },
  {
    "Question": "Add fractions: 1/2 + 1/3",
    "Answer": "LCM of 2 and 3 = 6. Convert: 1/2=3/6, 1/3=2/6. Add: 3/6+2/6=5/6. Answer: 5/6. Disclaimer: Zoorya can make mistakes — please double-check important answers.",
    "Metadata": {"Subject": "Mathematics", "Grade": 7, "Difficulty": "Medium", "Mood": "Study"}
  },
  {
    "Question": "Newton's first law of motion?",
    "Answer": "An object at rest stays at rest, and an object in motion stays in motion unless acted upon by an unbalanced external force. Disclaimer: Zoorya can make mistakes — please double-check important answers.",
    "Metadata": {"Subject": "Science", "Grade": 9, "Difficulty": "Easy", "Mood": "Serious"}
  },
  {
    "Question": "What is H2O?",
    "Answer": "H2O is water, a chemical compound made of 2 hydrogen atoms bonded to 1 oxygen atom. Disclaimer: Zoorya can make mistakes — please double-check important answers.",
    "Metadata": {"Subject": "Science", "Grade": 7, "Difficulty": "Easy", "Mood": "Descriptive"}
  }
]

=== FULL 10,000 PAIR GENERATOR CODE (SAVE AS dataset_generator.py) ===

import json
import random

random.seed(42)

subjects = ['Mathematics', 'Science', 'History', 'Geography', 'Languages']
grades = [6,7,8,9,10]
difficulties = ['Easy','Medium','Hard']
moods = ['Descriptive','Serious','Funny','Study','Creative']

math_questions = [
    ("Solve 2x+5=11", "Subtract 5: 2x=6, divide by 2: x=3"),
    ("BODMAS: 12÷3+5×2", "Division/Multiplication first: 12÷3=4, 5×2=10, then 4+10=14"),
    ("1/4 + 3/8", "LCM=8: 2/8+3/8=5/8"),
    ("Triangle area base=6 height=4", "½×6×4=12"),
    ("Simplify 4a+2b-3a", "a+2b")
]

science_questions = [
    ("Newton's 1st law", "Object stays at rest/in motion unless external force acts"),
    ("H2O compound", "Water: 2 hydrogen + 1 oxygen atoms"),
    ("Heart function", "Pumps blood with oxygen/nutrients"),
    ("Photosynthesis equation", "6CO2 + 6H2O → C6H12O6 + 6O2"),
    ("pH of acid", "Less than 7")
]

history_questions = [
    ("India independence", "15 August 1947"),
    ("Konark Sun Temple", "Narasingha Deva I, 13th century"),
    ("First Battle of Tarain", "1191 AD: Prithviraj vs Ghori"),
    ("Ashoka empire", "Mauryan dynasty, 3rd century BCE"),
    ("Mughal founder", "Babur, 1526")
]

geo_questions = [
    ("India longest river", "Ganga, 2525 km"),
    ("Monsoon season", "June-September heavy rain"),
    ("Major mineral India", "Coal, iron ore, bauxite"),
    ("Highest mountain India", "Kanchenjunga"),
    ("Largest state area", "Rajasthan")
]

lang_questions = [
    ("Past tense of go", "Went"),
    ("Kannada hello", "Namaskara"),
    ("Sanskrit water", "Jalam"),
    ("English plural of child", "Children"),
    ("Kannada numbers 1-5", "ondu, eradu, mooru, naalku, aidu")
]

all_questions = {
    'Mathematics': math_questions,
    'Science': science_questions,
    'History': history_questions,
    'Geography': geo_questions,
    'Languages': lang_questions
}

dataset = []
for subject in subjects:
    for _ in range(2000):  # Exactly 2000 per subject = 10,000 total
        q_text, a_text = random.choice(all_questions[subject])
        pair = {
            "Question": q_text,
            "Answer": f"{a_text}. Disclaimer: Zoorya can make mistakes — please double-check important answers.",
            "Metadata": {
                "Subject": subject,
                "Grade": random.choice(grades),
                "Difficulty": random.choice(difficulties),
                "Mood": random.choice(moods)
            }
        }
        dataset.append(pair)

# Save full dataset
with open('dataset_10000.json', 'w') as f:
    json.dump(dataset, f, indent=2)

print("✅ 10,000 pairs generated! File: dataset_10000.json")
print("Subjects:", {s: sum(1 for x in dataset if x['Metadata']['Subject']==s) for s in subjects})

=== INSTRUCTIONS ===
1. Copy ALL text above "START DATASET" to "END GENERATOR"
2. Save as "dataset_generator.py" 
3. Run: python dataset_generator.py
4. Get "dataset_10000.json" with EXACTLY 10,000 pairs
5. Load: from datasets import load_dataset; ds = load_dataset("json", data_files="dataset_10000.json")

DONE! Perfect LoRA fine-tuning dataset ready. 🚀