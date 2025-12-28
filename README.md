# 🎙️ Simple Voice Recorder (Python)

A small command-line voice recording tool built using Python.  
This project records audio from the system microphone and saves it as a `.wav` file with a timestamped filename.

The main purpose of this project is learning:
- how audio recording works in Python
- how to build a CLI-based tool
- how to handle files and arguments cleanly

---

## ✨ Features

- Record audio from microphone
- Command-line interface (CLI)
- Configurable recording duration
- Mono or stereo audio support
- Customizable sample rate
- Timestamped output files
- Automatic `recordings/` folder creation

---

## 🛠️ Tech Stack

- Python 3
- sounddevice
- scipy

---

## 📦 Installation

Install dependencies using:

```bash
pip install -r requirements.txt

---

#▶️ How to Run

Basic usage:

```bash
python voice_recorder.py --duration 5
---
#📁 Output

Recorded audio files are saved as:

recordings/recording_YYYYMMDD_HHMMSS.wav
