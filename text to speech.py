import pyttsx3

def speak(c):
    engine=pyttsx3.init()
    engine.setProperty('rate',140)
    engine.say(c)
    engine.runAndWait()
    engine.stop()

while True:
    speak("Enter Command : ")
    cmd=input("Enter Command : ")
    speak(cmd)

