# Voice Assistant

A voice assistant that records your speech, transcribes it, generates a response using an LLM, and speaks it back using text-to-speech.

## Features

- 🎙️ Voice recording via microphone
- 📝 Transcription using Whisper (via Groq)
- 🧠 LLM responses using LLaMA 3.3 (via Groq)
- 🔊 Text-to-speech using Edge TTS

## Setup

1. Clone the repo and install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Create a `.env` file with your Groq API key:
   ```
   GROQ_API_KEY=your_api_key_here
   ```

3. Run the assistant:
   ```bash
   python app.py
   ```

## Usage

- Press **Enter** to start recording
- Press **Enter** again to stop and get a response
- Say **"exit"**, **"quit"**, **"stop"**, or **"bye"** to end the session
