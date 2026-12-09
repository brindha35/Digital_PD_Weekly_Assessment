
from fastapi import FastAPI

from app.tasks import start_ingestion_task, get_task_status


app = FastAPI(
    title="Multi-Format Document Ingestion API",
    description="PDF, DOCX and Excel document ingestion",
    version="1.0"
)


@app.get("/")
def home():
    return {
        "message": "Document Ingestion API is running"
    }


@app.post("/ingest")
def ingest():
    task_id = start_ingestion_task()

    return {
        "message": "Ingestion started",
        "task_id": task_id
    }


@app.get("/status/{task_id}")
def check_status(task_id: str):
    status = get_task_status(task_id)

    return {
        "task_id": task_id,
        "status": status
    }
