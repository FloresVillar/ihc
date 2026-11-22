import speech_recognition as sr
import pyttsx3

recognizer = sr.Recognizer()
tts = pyttsx3.init()

print("🎤 Di algo...")
with sr.Microphone() as source:
    recognizer.adjust_for_ambient_noise(source)
    audio = recognizer.listen(source)

try:
    text = recognizer.recognize_google(audio, language="es-ES")
    print(f"Escuché: {text}")
    tts.say(f"Dijiste: {text}")
    tts.runAndWait()
except sr.UnknownValueError:
    print("No entendí")
except sr.RequestError:
    print("Error de conexión")
    