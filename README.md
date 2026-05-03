# Facial Recognition / Emotion Detection Web App

This is a simple Flask project that streams webcam video to a web page for emotion detection.

## Features

- Flask web server
- Live video stream endpoint (`/video`)
- Basic frontend page (`/`) to show the stream

## Project Structure

```text
Facial recognition/
├── app.py
├── camera.py
├── requirements.txt
├── templates/
│   └── index.html
└── README.md
```

## Requirements

- Python 3.8+
- Flask
- OpenCV (usually required for webcam capture inside `camera.py`)
- A working webcam

Install dependencies:

```bash
pip install -r requirements.txt
```

Optional (recommended) virtual environment:

```bash
python -m venv .venv
# Windows PowerShell
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## How to Run

1. Open terminal in the project folder.
2. Run:

```bash
python app.py
```

3. Open browser:

```text
http://127.0.0.1:5000/
```
