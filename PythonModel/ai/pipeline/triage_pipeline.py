from ai.models.qwen_client import extract_report
from ai.embeddings.vector_store import retrieve_context
from ai.retrievers.medical_retriever import medical_reasoning
from safety.emergency_detectors import detect
from safety.validator import validate
from database.logger import log_triage


def triage(symptoms, image=None):

    # Emergency detection
    if detect(symptoms):

        result = {
            "department": "Emergency",
            "urgency": "Emergency",
            "reasoning": "Emergency symptoms detected",
            "next_steps": ["Seek immediate medical attention"],
            "disclaimer": "Not a diagnosis"
        }

        # Save log
        log_triage(
            symptoms,
            result["department"],
            result["urgency"],
            result["reasoning"]
        )

        return result


    report_text = ""

    if image:
        report_text = extract_report(image)

    query = symptoms + report_text

    context = retrieve_context(query)

    final_context = f"""
Symptoms:
{symptoms}

Report:
{report_text}

Medical routing knowledge:
{context}
"""

    # LLM reasoning
    response = medical_reasoning(final_context)

    # Validate output
    result = validate(response)

    # Save to database
    log_triage(
        symptoms,
        result["department"],
        result["urgency"],
        result["reasoning"]
    )

    return result