import ollama


def extract_report(image_path):
    """
    Uses Qwen model via Ollama to extract text from medical report images
    """

    response = ollama.chat(
        model="qwen2.5:7b",
        messages=[
            {
                "role": "user",
                "content": "Extract all medical information from this report image.",
                "images": [image_path],
            }
        ]
    )

    return response["message"]["content"]