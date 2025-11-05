import streamlit as st
import requests
import time

API_BASE = st.secrets.get("api_base", "http://localhost:8000")

st.title("MLXocr — Demo UI (Scaffold)")

uploaded_file = st.file_uploader("Upload image for OCR", type=["png", "jpg", "jpeg", "pdf"])
if uploaded_file:
    st.image(uploaded_file)
    if st.button("Process"):
        files = {"file": (uploaded_file.name, uploaded_file.getvalue())}
        resp = requests.post(f"{API_BASE}/ocr", files=files)
        if resp.status_code == 200:
            job_id = resp.json().get("job_id")
            st.success(f"Enqueued job {job_id}")
            placeholder = st.empty()
            for i in range(60):
                r = requests.get(f"{API_BASE}/jobs/{job_id}")
                if r.status_code == 200:
                    data = r.json()
                    placeholder.text(f"Status: {data.get('status')}")
                    if data.get("result"):
                        st.subheader("Result")
                        st.code(data.get("result"))
                        break
                else:
                    placeholder.text("Waiting for job...")
                time.sleep(1)
        else:
            st.error("Failed to enqueue job")
