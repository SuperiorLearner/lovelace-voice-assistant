# Lovelace - AI Voice Assistant

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![Ada Lovelace](https://img.shields.io/badge/Ada%20Lovelace-9B59B6)



Meet **Lovelace** - an AI voice assistant I built and named after **Ada Lovelace**.

I’ve worked on mini projects before, but this one is a bit bigger and a lot more fun. 

---

## Features

- **Wake-word detection** → responds only when you call it
- **Smart commands** → quickly open common websites
- **Music mode** → fuzzy-match a song request from `musicLibrary.py`
- **News briefing** → fetch and read headlines aloud
- **AI integration** → conversational fallback powered by GenAI
- **Natural speech** → human-like voice output using `edge-tts`

---

## Project structure
- `main.py` — the main loop: listens, interprets, runs commands
- `api.py` — API setup for AI integration and news feed
- `musicLibrary.py` — simple mapping of song names → YouTube URLs
- `requirements.txt` — install dependencies from here

---

## Getting started

Clone this repo:

```bash
git clone https://github.com/smrahman-dev/lovelace-voice-assistant.git
cd lovelace-voice-assistant
```

Install dependencies:

```bash
pip install -r requirements.txt  
```
Set your API keys as environment variables (required: OPENROUTER_API_KEY, NEWS_API_KEY)

Windows (Command Prompt):

```bash
setx OPENROUTER_API_KEY "sk-xxxx"
setx NEWS_API_KEY "newsapi-xxxx"
```

Run LoveLace:

```bash
python main.py
```

---

## How to use

- Wake it up: say **hello**, **ada**, or **lovelace**
- Open sites: **“open google”**, **“open youtube”**
- Play music: **“play shape of you”** (fuzzy-matched from `musicLibrary.py`)
- Get news: say **“news”** to hear the top headlines
- Exit: **“shutdown”**, **“quit”**, or **“terminate”**
- Wake it up: say **hello**, **ada**, or **lovelace**
- Open sites: **“open google”**, **“open youtube”**
- Play music: **“play shape of you”** (fuzzy-matched from `musicLibrary.py`)
- Get news: say **“news”** to hear the top headlines
- Exit: **“shutdown”**, **“quit”**, or **“terminate”**

---

                                              

**Thank You**!
