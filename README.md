# Fish Audio S2.1 Pro — Arabic TTS

A lightweight Text-to-Speech application built with **Fish Audio S2.1 Pro** through the Fish Audio API.

This project was developed as **Project C** of the TTS evaluation assignment, with a primary focus on Arabic speech generation and evaluation.

---

## Project Overview

This project provides a Gradio-based interface for generating Arabic speech using the Fish Audio S2.1 Pro model.

The application allows the user to:

- Enter Arabic text.
- Generate speech through the Fish Audio API.
- Listen to the generated audio directly in the interface.
- Download the generated WAV audio.
- Upload an optional reference audio file for the voice-cloning evaluation workflow.
- Display generation information and timing.
- Track the number of characters in the input text.

---

## Model

**Model:** Fish Audio S2.1 Pro  
**API Model:** `s2.1-pro-free`  
**Language tested:** Arabic (`ar`)  
**Backend:** Fish Audio API

Fish Audio S2 is a multilingual expressive TTS model supporting fine-grained natural-language control over speech characteristics such as emotion, pitch, speaking style, and delivery.

Official model information:

https://fish.audio/s2/

---

## Project Structure

```text
fish-audio-s2-pro/
│
├── app.py
├── test_api.py
├── src/
│   └── fish_service.py
│
├── outputs/
│   └── Generated audio files
│
├── .gitignore
└── README.md
Main Files
app.py
The main Gradio application.
It provides:
Arabic text input
Character counter
Optional reference audio upload
Speech generation
Audio playback
Audio download
Generation information
src/fish_service.py
Contains the Fish Audio API integration and TTS generation logic.
test_api.py
Used to verify that the Fish Audio API connection and speech generation are working correctly.
Requirements
Recommended environment:
Python 3.11+
macOS / Linux / Windows
Internet connection
Fish Audio API access
The project was tested through the Fish Audio API rather than running the approximately 5B-parameter model locally.
This avoids requiring a large local GPU and allows the application to run on hardware without sufficient GPU memory.
Installation
Clone the repository:
git clone https://github.com/22000604/fish-audio-s2-pro-tts.git
Enter the project directory:
cd fish-audio-s2-pro-tts
Create a virtual environment:
python3 -m venv .venv
Activate it on macOS/Linux:
source .venv/bin/activate
Install the required dependencies:
pip install -r requirements.txt
API Configuration
The Fish Audio API requires an API key.
The API key should be stored as an environment variable and should never be committed to GitHub.
Example:
export FISH_API_KEY="YOUR_API_KEY"
Do not place the real API key directly inside Python source code.
Running the Application
Start the Gradio application:
python app.py
The terminal will provide a local Gradio URL.
Open the URL in a browser and enter Arabic text.
Example:
مرحبًا بكم في هذا الاختبار. اليوم سنختبر قدرة النموذج على إنتاج كلام عربي واضح وطبيعي مع الحفاظ على النطق والإيقاع المناسبين.
Click:
Generate Speech

