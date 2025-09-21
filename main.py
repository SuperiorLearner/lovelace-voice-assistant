import speech_recognition as sr
import edge_tts
import pygame
import tempfile
import os
import webbrowser
import requests
import difflib
import asyncio
from library import music, SITES
from api import client, MODEL, NEWS_API_KEY, NEWS_API_URL


#Initialize components
recognizer = sr.Recognizer()
pygame.mixer.init()

def speak(text):
    print(f"Lovelace: {text}")
    async def tts():
        comm = edge_tts.Communicate(text, "en-US-AriaNeural")
        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as f:
            await comm.save(f.name)
            return f.name
    path = asyncio.run(tts())
    pygame.mixer.music.load(path)
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy(): 
        pygame.time.Clock().tick(10)
    pygame.mixer.music.unload()
    os.remove(path)

def listen():
    try:
        with sr.Microphone() as src:
            audio = recognizer.listen(src, timeout=5, phrase_time_limit=5)
        return recognizer.recognize_google(audio).lower()
    except:
        return ""


def process_command(cmd):
    # Shutdown
    if any(w in cmd for w in ["shutdown", "quit", "terminate"]):
        speak("Shutting down. Goodbye!")
        exit(0)

    # Websites
    for site, url in SITES.items():
        if f"open {site}" in cmd:
            webbrowser.open(url)
            speak(f"Opening {site.title()}")
            return True

    # Music
    if cmd.startswith("play"):
        if words := cmd.split()[1:]:
            song = " ".join(words)
            match = difflib.get_close_matches(song, music.keys(), n=1, cutoff=0.5)
            if match:
                webbrowser.open (music[match[0]])
                speak(f"Playing {match[0]}")
            else:
                speak(f"{song} not found")
        else:
            speak("Please specify a song")
        return True

    # News
    if "news" in cmd:
        try:
            r = requests.get(f"{NEWS_API_URL}&apiKey={NEWS_API_KEY}")
            for article in r.json().get('articles', [])[:3]:
                if title := article.get('title'):
                    speak(title)
        except:
            speak("Unable to fetch news")
        return True

    # AI fallback
    try:
        completion = client.chat.completions.create(
            model=MODEL,
            messages=[{"role": "system", "content": "You are Lovelace, my witty voice assistant. Always reply in one short line, max 160 characters, concise, context-aware. Never break code blocks."},
                     {"role": "user", "content": cmd}])
        speak(completion.choices[0].message.content)
    except Exception as e:
        speak(f"AI error: {e}")
    return True


def main():
    speak("Initializing...")
    with sr.Microphone() as src:
        print("🎤 Calibrating Microphone for noise cancellation... (1s)")
        recognizer.adjust_for_ambient_noise(src, duration=1)

    while True:
        print("🎤 Recognizing...")
        if any(w in listen() for w in ["hello", "ada", "lovelace"]):
            speak("System online, I am hearing you.")
            while True:
                print("🎤 Listening...")
                if cmd := listen():
                    process_command(cmd)
                else:
                    print("I didn't catch that, please repeat.")

if __name__ == "__main__":
    main()