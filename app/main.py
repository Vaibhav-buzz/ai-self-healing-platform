from fastapi import FastAPI
from workflows.incident_workflow import run_incident_workflow

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/incident")
def incident(payload: dict):
    return run_incident_workflow(payload)
