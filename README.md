# MLXocr — Scaffolded Demo (scaffold-initial)

This repository contains a minimal scaffold for a toy OCR pipeline inspired by DeepSeek-OCR.
Philosophy: one step at a time — simple, working, and incrementally improved.

What is included
- FastAPI backend with simple POST /ocr endpoint (enqueue job)
- RQ + Redis worker to run a local `run_ocr.py` script
- Streamlit demo UI for upload and polling job status
- Dockerfile + docker-compose to run services locally
- Minimal SDK client for quick scripting

Quick start (dev, local)
1. Install Docker & Docker Compose.
2. Build and start services:
   - docker compose up --build
3. Run Streamlit UI (optional locally):
   - pip install -r requirements.txt
   - streamlit run app/streamlit_app.py
4. Use the UI or curl against FastAPI at http://localhost:8000

Project layout
- src/: main FastAPI app, worker, run_ocr
- app/: Streamlit front-end
- sdk/: minimal Python client
- docker-compose.yml, Dockerfile, requirements.txt

Next steps
- Replace run_ocr.py dummy logic with actual model inference from DeepSeek-OCR codebase.
- Add MinIO or S3 persistence for token blobs.
- Harden auth, logging, and CI.