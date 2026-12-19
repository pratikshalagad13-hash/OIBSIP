
# Python Voice Assistant

## Project Description
A Python-based Voice Assistant that listens to
voice commands and responds using speech.

## Features
- Voice Recognition
- Greeting Response
- Current Time and Date
- Google Web Search
- Text-to-Speech
- Error Handling

## Technologies Used
- Python
- SpeechRecognition
- pyttsx3
- datetime
- webbrowser
- PyAudio

## Installation
pip install -r requirements.txt

## Run Project
python voice_assistant.py

## Privacy
The microphone captures voice input when listening.
Google Speech Recognition is used to process speech,
so audio is sent to Google's recognition service.
The application does not intentionally save audio recordings.
