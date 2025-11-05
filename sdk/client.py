import requests

class MLXocrClient:
    def __init__(self, base_url="http://localhost:8000"):
        self.base = base_url.rstrip("/")

    def upload(self, path):
        with open(path, "rb") as f:
            files = {"file": (path, f)}
            r = requests.post(f"{self.base}/ocr", files=files)
            r.raise_for_status()
            return r.json().get("job_id")

    def status(self, job_id):
        r = requests.get(f"{self.base}/jobs/{job_id}")
        r.raise_for_status()
        return r.json()
