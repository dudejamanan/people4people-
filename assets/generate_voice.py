import subprocess
import os

with open("quote.txt", "r", encoding="utf-8") as f:
    quote = f.read().strip()

piper_path = r"tts\piper\piper.exe"
model_path = r"tts\piper\en_US-lessac-medium.onnx"

print("Piper exists:", os.path.exists(piper_path))
print("Model exists:", os.path.exists(model_path))

subprocess.run(
    [
        piper_path,
        "--model",
        model_path,
        "--output_file",
        "voice.wav",
        "--length_scale",
        "1.5"
    ],
    input=quote,
    text=True,
    check=True
)

print("Voice generated!")