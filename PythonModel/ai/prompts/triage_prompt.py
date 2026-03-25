def build_prompt(symptoms, context):

    prompt = f"""
You are a hospital triage assistant.

You do NOT diagnose diseases.
You ONLY suggest the correct medical department.

Symptoms:
{symptoms}

Medical context:
{context}

Return JSON with:
department
urgency
reasoning
next_steps
disclaimer
"""

    return prompt