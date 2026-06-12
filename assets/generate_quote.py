import requests

prompt = """
Generate one motivational quote.

Requirements:
- 20 to 35 words
- Powerful
- Emotional
- Original
- Suitable for a YouTube Shorts narration for 15 seconds

Output only the quote.
"""

response = requests.post(
    "http://localhost:11434/api/generate",
    json={
        "model": "qwen3.5:4b",
        "prompt": prompt,
        "stream": False,
        "think": False
    }
)

quote = response.json()["response"].strip()

print(quote)

with open("quote.txt", "w", encoding="utf-8") as f:
    f.write(quote)