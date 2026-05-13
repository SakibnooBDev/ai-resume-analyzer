import ollama
from utils.prompts import build_prompt

def analyze_resume_match(resume_text, jd_text, model):
    prompt = build_prompt(resume_text, jd_text)

    response = ollama.chat(
        model=model,
        messages=[{"role": "user", "content": prompt}]
    )

    return response["message"]["content"]