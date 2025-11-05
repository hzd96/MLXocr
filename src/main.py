from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import JSONResponse
from redis import Redis
from rq import Queue
import uuid
import os
import shutil

from pydantic import BaseModel

app = FastAPI(title="MLXocr - Scaffold API")

redis_url = os.getenv("REDIS_URL", "redis://localhost:6379/0")
redis_conn = Redis.from_url(redis_url)
q = Queue(connection=redis_conn)

STORAGE_DIR = os.getenv("STORAGE_DIR", "storage")
os.makedirs(STORAGE_DIR, exist_ok=True)

class JobStatus(BaseModel):
    job_id: str
    status: str
    result: str | None = None

@app.post("/ocr")
async def ocr_upload(file: UploadFile = File(...)):
    # save uploaded file to storage
    job_id = str(uuid.uuid4())
    filename = f"{job_id}_{file.filename}"
    path = os.path.join(STORAGE_DIR, filename)
    with open(path, "wb") as f:
        shutil.copyfileobj(file.file, f)

    # enqueue job: worker will process and write result file
    job = q.enqueue("src.worker.process_file", path, job_id, timeout=3600)
    return JSONResponse({"job_id": job.id})

@app.get("/jobs/{job_id}", response_model=JobStatus)
def get_job(job_id: str):
    job = q.fetch_job(job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    status = job.get_status()
    result = None
    # attempt to read result if available
    result_path = os.path.join(STORAGE_DIR, f"{job_id}_result.txt")
    if os.path.exists(result_path):
        with open(result_path, "r", encoding="utf-8") as f:
            result = f.read()
    return JobStatus(job_id=job_id, status=status, result=result)
