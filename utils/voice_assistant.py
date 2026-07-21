import speech_recognition as sr
import pyttsx3


def listen_voice():

    recognizer = sr.Recognizer()

    with sr.Microphone() as source:

        recognizer.adjust_for_ambient_noise(source)

        audio = recognizer.listen(source)


    try:

        text = recognizer.recognize_google(audio)

        return text


    except:

        return "Sorry, I could not understand."


def speak_text(text):

    engine = pyttsx3.init()

    engine.say(text)

    engine.runAndWait()