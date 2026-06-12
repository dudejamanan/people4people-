import subprocess
import sys

from pathlib import Path
import os

from datetime import datetime

with open("pipeline.log", "a", encoding="utf-8") as log:
    log.write(f"\n=== {datetime.now()} ===\n")

BASE_DIR = Path(__file__).resolve().parent
os.chdir(BASE_DIR)

steps = [
    "generate_quote.py",
    "generate_voice.py",
    "create_video.py",
    "generate_metadata.py",
    "upload_video.py"
]

for step in steps:
    try:
        print(f"Running {step}")
        subprocess.run(
            [sys.executable, step],
            check=True
        )
        print(f"✓ {step} completed")
        log.write(f"SUCCESS: {step}\n")

    except subprocess.CalledProcessError as e:
        print(f"✗ {step} failed")
        print(e)
        log.write(f"FAILED: {step}\n")
        break