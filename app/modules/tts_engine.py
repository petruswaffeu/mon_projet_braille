import pyttsx3

def speak_text(text):
    engine = pyttsx3.init()
    engine.setProperty('rate', 160)    # vitesse de lecture
    engine.setProperty('volume', 1.0)  # volume maximum
    engine.say(text)
    engine.runAndWait()