import ollama
from ai.prompts.triage_prompt import build_prompt

def medical_reasoning(symptoms, context):

    prompt = build_prompt(symptoms, context)

    response = ollama.generate(
        model="mistral:7b",
        prompt=prompt
    )

    return response["response"]