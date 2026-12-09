
from concurrent.futures import ThreadPoolExecutor
from uuid import uuid4

from app.ingestion import ingest_documents


executor = ThreadPoolExecutor(max_workers=2)

task_status = {}


def start_ingestion_task():
    """Start ingestion in the background and return a task ID."""

    task_id = str(uuid4())

    task_status[task_id] = "PENDING"

    def run_task():
        task_status[task_id] = "RUNNING"

        try:
            ingest_documents()
            task_status[task_id] = "SUCCESS"
        except Exception as error:
            task_status[task_id] = f"FAILED: {error}"

    executor.submit(run_task)

    return task_id


def get_task_status(task_id):
    return task_status.get(task_id, "TASK NOT FOUND")
