"""
run_ocr.py

A minimal wrapper for running OCR on a given image path.
For scaffold purposes this script returns a dummy result or uses a very lightweight method.
Replace the body of `run_ocr` with calls into DeepSeek-OCR model code when ready.
"""

import sys
import time
from pathlib import Path

def run_ocr(image_path: str) -> str:
    # Simple placeholder: pretend to process and return dummy text
    time.sleep(1)  # simulate work
    p = Path(image_path)
    return f"[DUMMY OCR] Processed {p.name}"

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python run_ocr.py path/to/image")
        sys.exit(1)
    img = sys.argv[1]
    text = run_ocr(img)
    print(text)