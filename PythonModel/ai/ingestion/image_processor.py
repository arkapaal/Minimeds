import ollama
import os


def extract_medical_text(image_path: str) -> str:
    """
    Uses Qwen model via Ollama to extract text from medical images
    like prescriptions, reports, lab results etc.
    """

    if not os.path.exists(image_path):
        raise FileNotFoundError(f"Image not found: {image_path}")

    try:

        response = ollama.chat(
            model="qwen2.5:7b",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a medical document assistant. "
                        "Extract all readable medical information "
                        "from the given report image. "
                        "Do NOT diagnose anything."
                    )
                },
                {
                    "role": "user",
                    "content": "Extract the medical text from this image.",
                    "images": [image_path]
                }
            ]
        )

        extracted_text = response["message"]["content"]

        return extracted_text

    except Exception as e:

        print("Image processing error:", e)
        return ""