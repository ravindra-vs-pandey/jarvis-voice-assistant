import speech_recognition as sr #to recognize speech
import webbrowser# to open websites
import pyttsx3# to convert text to speech recognized by speech_recognition
import musicLibrary# to manage music links
import requests#to fetch news from NewsAPI
import os# to access environment variables
from dotenv import load_dotenv# to load environment variables
import google.generativeai as genai# to interact with Google Gemini AI

# Load environment variables
load_dotenv()
news_api_key = os.getenv("NEWS_API_KEY")# NewsAPI key
gen_api_key = os.getenv("GOOGLE_API_KEY")# Google Gemini API key

# Configure Gemini
genai.configure(api_key=gen_api_key)

# Initialize engine
engine = pyttsx3.init()
r = sr.Recognizer()
check = True

# Function to speak text
def speak(text):
    engine.say(text)
    engine.runAndWait()

# Function to ask Gemini AI for a summary
def ask_gen_ai(prompt):
    try:
        model = genai.GenerativeModel('gemini-2.0-flash')
        response = model.generate_content(f"give me short summary of 30 words on topic:{prompt}")
        print("Jarvis(AI) says:", response.text.strip())
        return response.text.strip()
    except Exception as e:
        print("Error with Gemini:", e)
        return "Sorry, I couldn't get a response from AI."

# Function to handle commands
def command(c):
    c_lower = c.lower()
    
    if c.lower().startswith("open "):
        parts = c_lower.split(" ")
        speak(f"Opening {parts[1]}")
        if len(parts) > 1:
            link = f"https://www.{parts[1]}.com"
            webbrowser.open(link)
        else:
            speak("Please specify the website name.")

    elif "open stack overflow" in c_lower:
        speak("Opening Stack Overflow")
        webbrowser.open("https://stackoverflow.com")

    elif "open github" in c_lower:
        speak("Opening GitHub")
        webbrowser.open("https://github.com")

    elif c_lower.startswith("play"):
        speak("Playing song")
        parts = c_lower.split(" ")
        if len(parts) > 1:
            song = parts[1]
            print("Playing song: " + song)
            link = musicLibrary.music.get(song)
            if link:
                webbrowser.open(link)
            else:
                speak("Sorry, I couldn't find that song.")
        else:
            speak("Please specify the song name.")

    elif "read me news" in c_lower:
        speak("Fetching the latest news for you")
        url = f"https://newsapi.org/v2/top-headlines?country=us&apiKey={news_api_key}"
        try:
            response = requests.get(url)# Fetch news from NewsAPI
            data = response.json()# convert response to JSON
            if data["status"] == "ok":
                for i, article in enumerate(data["articles"][:5]):# Get top 5 articles & [:5] to limit to 5 articles works like(i<=5)
                    print(article["title"])
                    speak(article["title"])
            else:
                speak("News fetch error: " + data.get("message", "Unknown error"))
        except:
            speak("Failed to fetch news. Check your connection or API key.")

    else:
        speak("Let me think about it")
        ai_reply = ask_gen_ai(c)
        speak(ai_reply)

if __name__ == "__main__":
    speak("Activating Jarvis...")
    speak("JARVIS activated successfully. How can I assist you today?")
    while check:
        try:
            with sr.Microphone() as source:
                print("Listening...")
                audio = r.listen(source)
            text1 = r.recognize_google(audio)
            print("You said: " + text1)

            if text1.lower() == "jarvis":
                speak("Yes?")
                with sr.Microphone() as source:
                    print("Listening command...")
                    audio = r.listen(source)
                text2 = r.recognize_google(audio)
                print("Command: " + text2)
                command(text2)

            elif text1.lower() == "deactivate":
                speak("Deactivating Jarvis")
                check = False

        except Exception as e:
            print("Error recognizing voice:", e)
            speak("Sorry, I didn’t catch that.")
