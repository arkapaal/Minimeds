from ai.embeddings.vector_store import retrieve_context
import ollama


def medical_reasoning(context):

    prompt = f"""
You are a hospital triage assistant.

Based on the following medical context, determine the correct hospital department.

Context:
{context}

Return JSON with:
department
urgency
reasoning
next_steps
disclaimer
"""

    response = ollama.generate(
        model="meditron:7b",
        prompt=prompt
    )

    return response["response"]