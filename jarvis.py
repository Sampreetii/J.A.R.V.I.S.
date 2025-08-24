import pyttsx3
import speech_recognition as sr
import pywhatkit

engine = pyttsx3.init()

def say(text):
    engine.say(text)
    engine.runAndWait()

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        say("Tell me the song name")
        audio = r.listen(source, timeout=5, phrase_time_limit=5)
    try:
        query = r.recognize_google(audio)
        return query
    except:
        say("Sorry, I could not understand")
        return ""

def run_jarvis(song=None):  # 👈 optional parameter
    if not song:  # if no song passed, listen
        song = listen()
    if song:
        say(f"Playing {song}")
        pywhatkit.playonyt(song)

if __name__ == "__main__":
    run_jarvis()
