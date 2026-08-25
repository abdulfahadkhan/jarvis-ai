import sounddevice as sd
from scipy.io.wavfile import write
from dotenv import load_dotenv
from openai import OpenAI
import pyttsx3

# Load API key from .env
load_dotenv()

# Connect to OpenAI
client = OpenAI()

# Jarvis voice
engine = pyttsx3.init()


def speak(text):
    print("\nJarvis:", text)
    engine.say(text)
    engine.runAndWait()


def record_audio(filename="recording.wav", duration=5):
    sample_rate = 44100

    print("\n🎤 Speak now...")

    audio = sd.rec(
        int(duration * sample_rate),
        samplerate=sample_rate,
        channels=1
    )

    sd.wait()

    write(filename, sample_rate, audio)

    print("✅ Recording complete!")

    return filename


def transcribe_audio(filename):
    print("📝 Converting your voice to text...")

    with open(filename, "rb") as audio_file:
        transcription = client.audio.transcriptions.create(
            model="gpt-4o-mini-transcribe",
            file=audio_file
        )

    return transcription.text


def ask_jarvis(question):
    print("🤖 Jarvis is thinking...")

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=(
            "You are Jarvis, a helpful AI voice assistant. "
            "Give short, natural answers suitable for speaking aloud.\n\n"
            f"User: {question}"
        )
    )

    return response.output_text


# Start Jarvis
speak("Hello. I am Jarvis. How can I help you?")

while True:

    audio_file = record_audio(duration=5)

    command = transcribe_audio(audio_file)

    print("\nYou:", command)

    if "stop" in command.lower() or "goodbye" in command.lower():
        speak("Goodbye. See you later!")
        break

    answer = ask_jarvis(command)

    speak(answer)