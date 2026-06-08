import sounddevice as sd
import soundfile as sf
import os
import tempfile
import asyncio
import edge_tts
import pygame

from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

sample_rate = 16000
max_duration = 30
sample = sample_rate * max_duration


def record_audio():
    input("Press Enter to start recording...")
    print("Recording... Press Enter to stop.")

    audio_data = sd.rec(
        sample,
        samplerate=sample_rate,
        channels=1,
        dtype="float32"
    )

    input()

    sd.stop()

    print("Recording stopped")

    tmp = tempfile.NamedTemporaryFile(
        suffix=".wav",
        delete=False
    )

    sf.write(tmp.name, audio_data, sample_rate)

    print(f"Saved audio: {tmp.name}")

    return tmp.name


def transcribe(audio_path):
    with open(audio_path, "rb") as file:
        output = client.audio.transcriptions.create(
            model="whisper-large-v3-turbo",
            file=file,
            response_format="text"
        )

    return str(output).strip()


def think(text):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": "You are a helpful voice assistant. Keep responses short and conversational."
            },
            {
                "role": "user",
                "content": text
            }
        ]
    )

    return response.choices[0].message.content


async def speak(text):
    file_name = "response.mp3"

    try:
        await edge_tts.Communicate(
            text=text,
            voice="en-US-JennyNeural"
        ).save(file_name)

        pygame.mixer.init()
        pygame.mixer.music.load(file_name)
        pygame.mixer.music.play()

        while pygame.mixer.music.get_busy():
            await asyncio.sleep(0.1)

        pygame.mixer.quit()

    except Exception as e:
        print(f"TTS Error: {e}")

    finally:
        if os.path.exists(file_name):
            try:
                os.remove(file_name)
            except:
                pass


while True:
    try:
        audio = record_audio()

        output = transcribe(audio)

        print("\nYou:", output)

        if any(word in output.lower() for word in ["exit", "quit", "stop", "bye"]):
            print("\nAssistant: Goodbye!")
            asyncio.run(speak("Goodbye!"))
            break

        response = think(output)

        print("\nAssistant:", response)

        asyncio.run(speak(response))

        if os.path.exists(audio):
            os.remove(audio) 

    except KeyboardInterrupt:
        print("\nExiting...")
        break

    except Exception as e:
        print(f"\nError: {e}")