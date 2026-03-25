import os

DATA_PATH = "data/medical_guidelines"

def load_documents():
    docs = []

    for file in os.listdir(DATA_PATH):
        if file.endswith(".txt"):
            with open(os.path.join(DATA_PATH, file)) as f:
                docs.append(f.read())

    return docs