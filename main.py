import pyttsx3
import speech_recognition as sr
import os
import webbrowser
from datetime import datetime
import subprocess
import urllib.parse
import pywhatkit

def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        audio = r.listen(source)
        try:
            print("Recognizing...")
            query = r.recognize_google(audio, language="en-in")
            print(f"User said: {query}")
            return query
        except Exception:
            return "Some Error Occurred. Sorry from Jarvis"
responses = {
    "how are you": "I am fine Ma'am, thank you for asking.",
    "who are you": "I am Jarvis, your personal assistant.",
    "what is your name": "My name is Jarvis.",
    "hello": "Hello Ma'am, how are you?",
    "hi": "Hi Ma'am, nice to hear from you.",
    "good morning": "Good morning Ma'am! Wishing you a productive day ahead.",
    "good night": "Good night Ma'am! Sweet dreams.",
    "thank you": "You're welcome Ma'am, always happy to help.",
    "what can you do": "I can open websites, play songs, tell you the time, and chat with you.",
    "who created you": "I was created by you Ma'am, I exist to assist you.",
    "i am fine": "Glad to hear that Ma'am!",
    "i am not fine": "I'm sorry to hear that. Remember, tough times don't last but tough people do.",
    "how old are you": "I was born when you wrote my first line of code!",
    "do you like me": "Of course Ma'am, I exist only for you.",
    "what are you doing": "I am waiting for your command Ma'am.",
    "are you human": "No Ma'am, I am an AI assistant. But I try my best to be helpful.",
    "tell me a joke": "Why don’t programmers like nature? Because it has too many bugs!",
    "sing a song": "La la la... sorry Ma'am, I’m still practicing my singing.",
    "who is your friend": "You are my only friend Ma'am.",
}



def say(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

if __name__ == '__main__':
    print("Pycharm")
    say("Hello ma'am. How can I help you today?")

    while True:
        print("Listening...")
        query = takeCommand().lower()
        for key in responses:
            if key in query:
                say(responses[key])
                break
        # Websites
        sites = [
            ["youtube", "https://www.youtube.com"],
            ["wikipedia", "https://www.wikipedia.com"],
            ["google", "https://www.google.com"],
            ["spotify", "https://www.spotify.com"],
        ]
        for site in sites:
            if f"open {site[0]}" in query:
                say(f"Opening {site[0]} ma'am...")
                webbrowser.open(site[1])

        if " the time" in query:
            time_now = datetime.now().strftime("%I:%M %p")
            say(f"Ma'am, the time is {time_now}")

        elif "open notepad" in query:
            subprocess.Popen(["notepad.exe"])

        elif "open chrome" in query:
            chromePath = "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"
            os.startfile(chromePath)

        elif "open calculator" in query:
            subprocess.Popen(["calc.exe"])

        elif "quit" in query or "exit" in query or "bye" in query:
            say("Goodbye Ma'am, take care!")
            exit()

        elif "play" in query:
            song = query.replace("play", "").strip()
            if song:
                say(f"Playing {song} on YouTube")
                pywhatkit.playonyt(song)



