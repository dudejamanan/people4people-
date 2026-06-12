# People4People 🎥🚀

An AI-powered YouTube Shorts automation pipeline that generates motivational content, converts it into speech, creates short-form videos, generates metadata, and uploads them automatically to YouTube.

Channel Link - https://www.youtube.com/@People4Peoplee

## Features

* AI-generated motivational quotes and speeches using Ollama + Qwen
* Offline text-to-speech generation using Piper
* Automated video creation with MoviePy
* Automatic title, description, and hashtag generation
* YouTube upload automation using the YouTube Data API
* Fully local execution with no paid APIs required
* Task Scheduler support for autonomous content publishing

---

## Project Workflow

```text
Generate Quote/Speech
          ↓
Generate Voice (Piper)
          ↓
Create Video
          ↓
Generate Metadata
          ↓
Upload to YouTube
```

---

## Project Structure

```text
people4people/
│
├── backgrounds/
├── music/
├── fonts/
├── output/
│
├── tts/
│   └── piper/
│
├── generate_quote.py
├── generate_voice.py
├── create_video.py
├── generate_metadata.py
├── upload_video.py
├── run_pipeline.py
│
├── requirements.txt
└── README.md
```

---

## Technologies Used

### AI & LLM

* Ollama
* Qwen 3.5

### Text-to-Speech

* Piper TTS

### Video Processing

* MoviePy
* FFmpeg

### Automation

* Python
* Windows Task Scheduler

### Uploading

* YouTube Data API v3

---

## Installation

### Clone Repository

```bash
git clone https://github.com/your-username/people4people.git
cd people4people
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Install Ollama

Download and install Ollama.

Pull a model:

```bash
ollama pull qwen3.5:4b
```

---

## Piper Setup

Download Piper and an English voice model.

Example:

```text
en_US-lessac-medium.onnx
en_US-lessac-medium.onnx.json
```

Place them inside:

```text
tts/piper/
```

---

## YouTube API Setup

1. Create a project in Google Cloud Console.
2. Enable YouTube Data API v3.
3. Create OAuth Desktop Credentials.
4. Download:

```text
client_secret.json
```

5. Place it in the project root.

The first upload will create:

```text
token.json
```

for future automatic authentication.

---

## Running

Generate and upload one short:

```bash
python run_pipeline.py
```

---

## Scheduling

Use Windows Task Scheduler to run:

```bash
python run_pipeline.py
```

at your desired posting frequency.

---

## Important Files Not Included

For security reasons, the following files should never be committed:

```text
client_secret.json
token.json
quote.txt
voice.wav
output/
pipeline.log
```

---

## Future Improvements

* Word-by-word animated captions
* Batch generation of multiple videos
* Advanced voice models
* Theme-aware background selection
* Analytics dashboard
* Multi-channel content generation
* FFmpeg-based rendering pipeline

---

## Disclaimer

This project is intended for educational and automation purposes. Users are responsible for ensuring compliance with YouTube policies, copyright requirements, and platform terms of service.

---

Built with ❤️ using Python, Ollama, Piper, MoviePy, and YouTube API.
