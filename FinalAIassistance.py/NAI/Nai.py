import webbrowser
import pyttsx3
import speech_recognition as sr
import wikipedia
from datetime import datetime
import requests
import wolframalpha
import os
import subprocess

# Initialize the text-to-speech engine
engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)

# Initialize the Wolfram Alpha client
wolfram_client = wolframalpha.Client("YEWLKQ-VA77463VXJ")

# API keys
NEWS_API_KEY = "ea373ff454a94fba9727e1574f52f553"
WEATHER_API_KEY = "2a1590ddbdd7ef9af61c1c1c3c9c1a6b"

def speak(text):
    engine.say(text)
    engine.runAndWait()

def get_time_of_day():
    current_hour = datetime.now().hour
    if 5 <= current_hour < 12:
        return "morning"
    elif 12 <= current_hour < 18:
        return "afternoon"
    elif 18 <= current_hour < 22:
        return "evening"
    else:
        return "night"

def greet():
    time_of_day = get_time_of_day()
    speak(f"Hello sir, Good {time_of_day}. I am Aura, your virtual assistant. How can I help you today?")

def listen():
    recognizer = sr.Recognizer()
    try:
        with sr.Microphone() as source:
            print("Listening...")
            recognizer.adjust_for_ambient_noise(source, duration=1)
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)
        print("Recognizing...")
        query = recognizer.recognize_google(audio, language='en-in')
        print(f"User said: {query}\n")
        return query.lower()
    except sr.UnknownValueError:
        print("Sorry, I didn't catch that. Could you please repeat?")
    except sr.RequestError:
        print("Sorry, my speech service is down. Please check your internet connection.")
    except Exception as e:
        print(f"An error occurred: {str(e)}")
    return ""

def open_website_or_app(name):
    try:
        if "." in name:  # Assume it's a website if it contains a dot
            url = f"https://{name}" if not name.startswith("http") else name
            speak(f"Opening {name}")
            webbrowser.open(url)
        else:
            speak(f"Attempting to open {name}")
            if os.name == 'nt':  # Windows
                os.startfile(name)
            elif os.name == 'posix':  # macOS and Linux
                subprocess.Popen(['open', name])
            else:
                speak("Sorry, I couldn't open the application on this operating system.")
    except Exception as e:
        speak(f"Sorry, I couldn't open {name}. {str(e)}")

def search_google(query):
    speak(f"Searching Google for {query}")
    webbrowser.open(f"https://www.google.com/search?q={query.replace(' ', '+')}")

def get_wikipedia_summary(query):
    try:
        return wikipedia.summary(query, sentences=2)
    except wikipedia.exceptions.DisambiguationError:
        return f"There are multiple results for {query}. Can you be more specific?"
    except wikipedia.exceptions.PageError:
        return f"I couldn't find any information about {query} on Wikipedia."

def get_current_time():
    current_time = datetime.now().strftime("%I:%M %p")
    return f"The current time is {current_time}"

def get_news(category="general"):
    url = f"https://newsapi.org/v2/top-headlines?country=us&category={category}&apiKey={NEWS_API_KEY}"
    try:
        response = requests.get(url)
        news = response.json()
        articles = news.get("articles", [])
        if articles:
            return articles[0]['title'] + ". " + articles[0]['description']
        else:
            return "Sorry, I couldn't find any news at the moment."
    except Exception as e:
        return f"Sorry, I couldn't fetch the latest news. Error: {str(e)}"

def get_weather(city):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_API_KEY}&units=metric"
    try:
        response = requests.get(url)
        data = response.json()
        if data["cod"] != "404":
            main = data["main"]
            temperature = main["temp"]
            humidity = main["humidity"]
            description = data["weather"][0]["description"]
            return f"The weather in {city} is {description}. The temperature is {temperature}°C with {humidity}% humidity."
        else:
            return "Sorry, I couldn't find weather information for that city."
    except Exception as e:
        return f"Sorry, I couldn't fetch the weather information. Error: {str(e)}"

def wolfram_alpha_query(query):
    try:
        res = wolfram_client.query(query)
        answer = next(res.results).text
        return answer
    except StopIteration:
        return "Sorry, I couldn't find a clear answer to that question."
    except Exception as e:
        return f"Sorry, an error occurred while processing your question. Error: {str(e)}"

def main():
    greet()

    while True:
        query = listen()

        if not query:
            continue

        if "open" in query:
            name = query.split("open", 1)[1].strip()
            open_website_or_app(name)
        elif "search" in query:
            search_query = query.split("search", 1)[1].strip()
            search_google(search_query)
        elif "what is" in query or "who is" in query or "tell me about" in query:
            answer = get_wikipedia_summary(query)
            speak(answer)
        elif "time" in query:
            speak(get_current_time())
        elif "news" in query:
            category = "general"
            if "technology" in query:
                category = "technology"
            elif "sports" in query:
                category = "sports"
            news = get_news(category)
            speak(news)
        elif "weather" in query:
            city = query.split("weather in", 1)[1].strip() if "weather in" in query else "New York"
            weather_info = get_weather(city)
            speak(weather_info)
        elif "calculate" in query or "solve" in query:
            question = query.replace("calculate", "").replace("solve", "").strip()
            answer = wolfram_alpha_query(question)
            speak(answer)
        elif "exit" in query or "goodbye" in query:
            speak("Goodbye! Have a great day.")
            break
        else:
            answer = wolfram_alpha_query(query)
            speak(answer)

if __name__ == "__main__":
    main()