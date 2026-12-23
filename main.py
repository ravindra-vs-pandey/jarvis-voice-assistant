"""Voice-controlled desktop assistant with speech, web, music, news, and Gemini features."""

import os
import webbrowser

import pyttsx3
import requests
import speech_recognition as sr
from dotenv import load_dotenv
import google.generativeai as genai

import musicLibrary

load_dotenv()
NEWS_API_KEY = os.getenv("NEWS_API_KEY")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
NEWS_URL = "https://newsapi.org/v2/top-headlines"

if GOOGLE_API_KEY:
    genai.configure(api_key=GOOGLE_API_KEY)

recognizer = sr.Recognizer()
engine = pyttsx3.init()


def speak(message: str) -> None:
    """Print and speak a short assistant response."""
    print(f"Jarvis: {message}")
    engine.say(message)
    engine.runAndWait()


def open_website(target: str) -> None:
    """Open a common site alias or a user-supplied web address."""
    aliases = {
        "github": "https://github.com",
        "google": "https://www.google.com",
        "youtube": "https://www.youtube.com",
        "stack overflow": "https://stackoverflow.com",
        "stackoverflow": "https://stackoverflow.com",
    }
    address = aliases.get(target.lower())
    if address is None:
        address = target if target.startswith(("https://", "http://")) else f"https://{target}"
    webbrowser.open(address)
    speak(f"Opening {target}")


def read_news() -> None:
    """Fetch and read up to five US top headlines."""
    if not NEWS_API_KEY:
        speak("News is unavailable. Add NEWS_API_KEY to your .env file.")
        return

    try:
        response = requests.get(
            NEWS_URL,
            params={"country": "us", "apiKey": NEWS_API_KEY},
            timeout=10,
        )
        response.raise_for_status()
        payload = response.json()
        articles = payload.get("articles", [])[:5]
        if not articles:
            speak("I couldn't find any headlines right now.")
            return
        for article in articles:
            title = article.get("title")
            if title:
                speak(title)
    except requests.RequestException as error:
        print(f"News request failed: {error}")
        speak("I couldn't reach the news service. Check your connection and API key.")
    except ValueError:
        speak("The news service returned an unreadable response.")


def ask_gemini(prompt: str) -> str:
    """Return a concise Gemini response, or a useful setup error."""
    if not GOOGLE_API_KEY:
        return "AI answers are unavailable. Add GOOGLE_API_KEY to your .env file."

    try:
        model = genai.GenerativeModel("gemini-2.0-flash")
        response = model.generate_content(
            f"Answer the user's question clearly and briefly: {prompt}"
        )
        answer = getattr(response, "text", None)
        return answer.strip() if answer else "I couldn't create a text response."
    except Exception as error:
        print(f"Gemini request failed: {error}")
        return "I couldn't reach Gemini. Check your connection and API key."


def handle_command(command_text: str) -> bool:
    """Run one command. Return False when the caller should stop."""
    command_text = command_text.strip()
    lowered = command_text.lower()
    if not lowered:
        speak("I didn't hear a command.")
        return True

    if lowered in {"deactivate", "quit", "exit", "stop"}:
        speak("Deactivating. Goodbye.")
        return False

    if lowered.startswith("open "):
        target = command_text[5:].strip()
        if target:
            open_website(target)
        else:
            speak("Tell me which website to open.")
        return True

    if lowered.startswith("play "):
        song = lowered[5:].strip()
        url = musicLibrary.music.get(song)
        if url:
            webbrowser.open(url)
            speak(f"Playing {song}")
        else:
            speak(f"I don't have a saved music link for {song}.")
            print("Available songs:", ", ".join(sorted(musicLibrary.music)))
        return True

    if lowered in {"news", "read the news", "read me news", "latest news"}:
        read_news()
        return True

    speak(ask_gemini(command_text))
    return True


def listen_for_command() -> str | None:
    """Listen for a short phrase and return recognized text, if any."""
    try:
        with sr.Microphone() as source:
            recognizer.adjust_for_ambient_noise(source, duration=0.4)
            print("Listening for 'Jarvis'...")
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=8)
        return recognizer.recognize_google(audio).strip()
    except sr.WaitTimeoutError:
        return None
    except sr.UnknownValueError:
        print("Speech wasn't clear enough to recognize.")
        return None
    except sr.RequestError as error:
        print(f"Speech recognition service failed: {error}")
        speak("Speech recognition is unavailable. Check your internet connection.")
        return None
    except (OSError, AttributeError) as error:
        print(f"Microphone/audio error: {error}")
        speak("I couldn't access the microphone. Check your audio setup.")
        return None


def main() -> None:
    """Wait for the wake word, then process one spoken command at a time."""
    speak("Jarvis is ready. Say Jarvis, followed by a command.")
    keep_running = True
    while keep_running:
        heard = listen_for_command()
        if not heard:
            continue

        lowered = heard.lower()
        if lowered in {"deactivate", "quit", "exit", "stop"}:
            keep_running = handle_command(heard)
            continue
        if lowered == "jarvis":
            speak("I'm listening.")
            command_text = listen_for_command()
            if command_text:
                keep_running = handle_command(command_text)
            continue
        if lowered.startswith("jarvis "):
            keep_running = handle_command(heard[7:])


if __name__ == "__main__":
    main()
