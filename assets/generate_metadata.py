import requests

with open("quote.txt", "r", encoding="utf-8") as f:
    quote = f.read().strip()

title_prompt = f"""
Quote:
{quote}

Generate a YouTube Shorts title.

Requirements:
- Under 60 characters
- Emotional
- Curiosity-driven

Return ONLY the title.
"""

description_prompt = f"""
Quote:
{quote}

Generate a short YouTube description.

Return ONLY the description.
"""

hashtags_prompt = f"""
Generate 10 YouTube motivation hashtags.

Return hashtags only.
"""

def generate(prompt):
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "qwen3.5:4b",
            "prompt": prompt,
            "stream": False,
            "think": False
        }
    )

    return response.json()["response"].strip()

title = generate(title_prompt)
description = generate(description_prompt)
hashtags = generate(hashtags_prompt)

with open("title.txt", "w", encoding="utf-8") as f:
    f.write(title)

with open("description.txt", "w", encoding="utf-8") as f:
    f.write(description)

with open("hashtags.txt", "w", encoding="utf-8") as f:
    f.write(hashtags)

print("Metadata generated successfully!")