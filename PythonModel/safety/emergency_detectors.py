EMERGENCY = [
"chest pain",
"unconscious",
"severe bleeding",
"stroke",
"difficulty breathing"
]

def detect(symptoms):

    for e in EMERGENCY:
        if e in symptoms.lower():
            return True

    return False