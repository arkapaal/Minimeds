from fastapi import FastAPI
from ai.pipeline.triage_pipeline import triage

app = FastAPI()

@app.get("/")
def home():
    return {"status":"Medical AI running"}

@app.post("/triage")

def triage_api(symptoms:str):

    result = triage(symptoms)

    return result