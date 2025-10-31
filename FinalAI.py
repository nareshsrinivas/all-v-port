import webbrowser
import pyttsx3
import speech_recognition as sr
import wikipedia
from datetime import datetime
import time

def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

def get_time_of_day():
    current_hour = datetime.now().hour
    if 6 <= current_hour < 12:
        return "morning"
    elif 12 <= current_hour < 18:
        return "afternoon"
    elif 18 <= current_hour < 22:
        return "evening"
    else:
        return "night"

def greet():
    time_of_day = get_time_of_day()
    speak(f"Hi sir, Good {time_of_day}")
    time.sleep(1)

def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("I am Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        audio = recognizer.listen(source)
        try:
            query = recognizer.recognize_google(audio)
            print("Your Requirement:", query)
            return query.lower()
        except sr.UnknownValueError:
            print("Sorry, I didn't understand.")
            return ""
        except sr.RequestError:
            print("Sorry, I couldn't reach the recognition service.")
            return ""

def open_website(url):
    speak(f"Opening {url}")
    webbrowser.open(f"{url}.com")

def search_on_website(website, query):
    speak(f"Searching for {query} on {website}")
    webbrowser.open(f"{website}/search?q={query.replace(' ', '+')}")

def answer_question(question):
    try:
        return wikipedia.summary(question, sentences=3)
    except wikipedia.exceptions.DisambiguationError as e:
        return f"There are multiple results for {question}. Can you be more specific?"
    except wikipedia.exceptions.PageError:
        return f"I couldn't find any information about {question}. Can you rephrase or ask something else?"

def main():
    greet()
    speak("Hello, I am Sowmya, your virtual laptop assistant. How can I assist you today?")

    while True:
        command = listen()

        if not command:
            continue

        if command in ["hi", "hello"]:
            speak("Hi there!")
        elif command.startswith("open "):
            website = command.split("open ")[1].strip()
            open_website(website)
        elif command.startswith("search "):
            query = command.split("search ")[1].strip()
            search_on_website("google.com", query)
        elif "exit" in command or "goodbye" in command:
            speak("Goodbye!")
            break
        else:
            response = answer_question(command)
            speak(response)

if __name__ == "__main__":
    main()
    
    
    
other code source

import webbrowser
import pyttsx3
import speech_recognition as sr
import wikipedia
from datetime import datetime
import time

def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

def get_time_of_day():
    current_hour = datetime.now().hour
    if 6 <= current_hour < 12:
        return "morning"
    elif 12 <= current_hour < 18:
        return "afternoon"
    elif 18 <= current_hour < 22:
        return "evening"
    else:
        return "night"

def greet():
    time_of_day = get_time_of_day()
    speak(f"Hi sir, Good {time_of_day}")
    time.sleep(1)

def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("I am Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        audio = recognizer.listen(source)
        try:
            query = recognizer.recognize_google(audio)
            print("Your Requirement:", query)
            return query.lower()
        except sr.UnknownValueError:
            print("Sorry, I didn't understand.")
            return ""
        except sr.RequestError:
            print("Sorry, I couldn't reach the recognition service.")
            return ""

def open_website(url):
    speak(f"Opening {url}")
    webbrowser.open(f"https://www.{url}.com")

def search_on_website(website_url, query):
    speak(f"Searching for {query} on {website_url}")
    webbrowser.open(f"{website_url}/search?q={query.replace(' ', '+')}")

def answer_question(question):
    try:
        return wikipedia.summary(question, sentences=3)
    except wikipedia.exceptions.DisambiguationError as e:
        return f"There are multiple results for {question}. Can you be more specific?"
    except wikipedia.exceptions.PageError:
        return f"I couldn't find any information about {question}. Can you rephrase or ask something else?"

def main():
    greet()
    speak("Hello, I am Sowmya, your virtual laptop assistant. How can I assist you today?")

    while True:
        command = listen()

        if not command:
            continue

        if command in ["hi", "hello"]:
            speak("Hi there!")
        elif command.startswith("open "):
            website = command.split("open ")[1].strip()
            open_website(website)
        elif command.startswith("search "):
            query = command.split("search ")[1].strip()
            search_on_website("https://www.google.com", query)
        elif "exit" in command or "goodbye" in command:
            speak("Goodbye!")
            break
        else:
            response = answer_question(command)
            speak(response)

if __name__ == "__main__":
    main()
    
    
    If require 
    pip install pyttsx3 SpeechRecognition wikipedia pyaudio
    