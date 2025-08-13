import os
import speech_recognition as sr
import webbrowser
import pyttsx3
import requests
import pygame
from openai import OpenAI
from gtts import gTTS

# Load API keys securely from environment variables
api_key = os.getenv("sk-proj-HPC_CEQNt-Cr8wh5R2aVz-Djnc3erkQajIZFzqYStbA4akgixm-tkBw5l7G52_Gv_m7TmijMmVT3BlbkFJmFz7iOALQrvnUcKhJKXsNR00PIovb9aQ0Xqh__Ln4aLKCqBGakbuBQcRnj8217lYqjIkfNc9I")
newsapi = os.getenv("5dd4c1d7f52448eb9628b30a0636d6e4")

if not api_key:
    print("OpenAI API key is missing! Set the OPENAI_API_KEY environment variable.")
    exit()

if not newsapi:
    print("News API key is missing! Set the NEWS_API_KEY environment variable.")
    exit()

client = OpenAI(api_key=sk-proj-HPC_CEQNt-Cr8wh5R2aVz-Djnc3erkQajIZFzqYStbA4akgixm-tkBw5l7G52_Gv_m7TmijMmVT3BlbkFJmFz7iOALQrvnUcKhJKXsNR00PIovb9aQ0Xqh__Ln4aLKCqBGakbuBQcRnj8217lYqjIkfNc9I)
recognizer = sr.Recognizer()

def speak(text):
    """Convert text to speech and play it without blocking execution."""
    tts = gTTS(text)
    tts.save("temp.mp3")

    pygame.mixer.init()
    pygame.mixer.music.load("temp.mp3")
    pygame.mixer.music.play()

    while pygame.mixer.music.get_busy():
        pygame.time.wait(200)

    pygame.mixer.quit()
    os.remove("temp.mp3")

def aiProcess(command):
    """Process the command using OpenAI API."""
    print("Sending request to OpenAI...")
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": command}
            ]
        )
        result = response.choices[0].message.content
        print("OpenAI Response:", result)
        return result
    except Exception as e:
        print("OpenAI API Error:", e)
        return "I encountered an error while processing your request."

def fetch_news():
    """Fetch top news headlines using News API."""
    try:
        r = requests.get(f"https://newsapi.org/v2/top-headlines?country=in&apiKey={newsapi}")
        if r.status_code == 200:
            data = r.json()
            articles = data.get("articles", [])
            if not articles:
                speak("No news articles found.")
                return
            for article in articles[:3]:  # Read only top 3 headlines
                speak(article["title"])
        else:
            speak("Sorry, I couldn't fetch the news.")
    except Exception as e:
        print("News API Error:", e)
        speak("There was an error fetching the news.")

def processCommand(c):
    """Perform actions based on voice command."""
    c = c.lower()

    if "open google" in c:
        webbrowser.open("https://google.com")
        speak("Opening Google.")
    elif "open youtube" in c:
        webbrowser.open("https://youtube.com")
        speak("Opening YouTube.")
    elif "news" in c:
        fetch_news()
    else:
        output = aiProcess(c)
        speak(output)

if __name__ == "__main__":
    speak("Initializing Jarvis...")
    while True:
        print("Listening for 'Jarvis' wake word...")
        try:
            with sr.Microphone() as source:
                recognizer.adjust_for_ambient_noise(source, duration=1)
                audio = recognizer.listen(source, timeout=5, phrase_time_limit=3)

            wake_word = recognizer.recognize_google(audio).lower()
            print("You said:", wake_word)

            if "jarvis" in wake_word:
                speak("Yes?")
                
                # Listen for actual command
                with sr.Microphone() as source:
                    print("Listening for command...")
                    recognizer.adjust_for_ambient_noise(source, duration=1)
                    audio = recognizer.listen(source)

                command = recognizer.recognize_google(audio)
                print("Command:", command)
                processCommand(command)

        except sr.UnknownValueError:
            print("Sorry, I didn't catch that.")
        except sr.RequestError:
            print("Network error. Check your internet connection.")
        except Exception as e:
            print("Error:", e)
