"""
Simple RQ worker script for scaffold.
It exposes a process_file function (importable by RQ) that:
 - runs run_ocr on the saved file
 - writes result to storage/<job_id>_result.txt
"""
import os
from src.run_ocr import run_ocr

def process_file(file_path: str, job_id: str):
    try:
        text = run_ocr(file_path)
        storage_dir = os.getenv("STORAGE_DIR", "storage")
        os.makedirs(storage_dir, exist_ok=True)
        result_path = os.path.join(storage_dir, f"{job_id}_result.txt")
        with open(result_path, "w", encoding="utf-8") as f:
            f.write(text)
        return {"status": "finished", "result_path": result_path}
    except Exception as e:
        return {"status": "failed", "error": str(e)}
