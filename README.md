# Jarvis Voice Assistant

A Python desktop voice assistant that listens for a **Jarvis** wake word and handles spoken commands. It combines speech recognition and text-to-speech with a small set of web shortcuts, a saved YouTube Music library, NewsAPI headlines, and Gemini answers.

This is a local learning project. Speech recognition uses Google's online recognition service, and the news and Gemini features send requests to their respective APIs. A microphone and internet connection are required for voice input and online features.

## Features

- Listen for “Jarvis” and then accept a command; also supports commands such as “Jarvis open GitHub” in one phrase.
- Open GitHub, Google, YouTube, Stack Overflow, or a supplied website address.
- Play a track from the small list in **musicLibrary.py** using YouTube Music.
- Read up to five current US top headlines through NewsAPI.
- Send other spoken prompts to Gemini for a concise response.
- Handle unclear speech, missing API keys, and common network or microphone errors with useful messages.

## Requirements

- Python 3.10 or later
- A working microphone and audio input support (PyAudio is used by SpeechRecognition)
- Internet access for speech recognition, Gemini, and NewsAPI
- API keys for the optional Gemini and news features

## Setup

Create and activate a virtual environment, then install the project dependencies:

~~~bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
~~~

On Windows PowerShell, activate the environment with:

~~~powershell
.venv/Scripts/Activate.ps1
~~~

Create a **.env** file in the project root and add the API keys you want to use:

~~~env
GOOGLE_API_KEY=your_gemini_api_key
NEWS_API_KEY=your_newsapi_key
~~~

Both keys are optional. Without GOOGLE_API_KEY, general AI questions are unavailable. Without NEWS_API_KEY, the news command is unavailable. Keep the real .env file private; it is ignored by Git.

Start the assistant:

~~~bash
python main.py
~~~

## Voice commands

| Say | Result |
| --- | --- |
| “Jarvis” then “open GitHub” | Opens GitHub in your browser |
| “Jarvis open Stack Overflow” | Opens Stack Overflow |
| “Jarvis play believer” | Opens a saved YouTube Music link |
| “Jarvis news” | Reads up to five US headlines |
| “Jarvis what is a Python decorator?” | Requests a short Gemini answer |
| “deactivate” | Stops the assistant |

Music titles are keys in **musicLibrary.py**; use one of those exact titles after “play”.

## Project files

- **main.py** — voice capture, command routing, API calls, and speech output
- **musicLibrary.py** — editable song-to-YouTube-Music links
- **requirements.txt** — direct Python dependencies
- **.env.example** — names of optional API variables (copy it to .env and fill in your own keys)

## Troubleshooting

- **Microphone or PyAudio errors:** Check that a microphone is available and that your Python environment can install and access PyAudio.
- **No voice is recognized:** Speak clearly in a quiet environment and check your internet connection; Google's recognition service is online.
- **News or AI is unavailable:** Check the matching API key in .env, your connection, and the provider's API access.
- **A song cannot be found:** Check the exact key in musicLibrary.py; the assistant does not search the music catalog online.

## Limitations

This is a small desktop prototype rather than an always-on production assistant. It does not provide offline speech recognition, a graphical interface, a general web search, or automatic song discovery. Gemini and NewsAPI usage may be subject to provider quotas and terms.
