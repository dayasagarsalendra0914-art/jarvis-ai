import pyttsx3
import speech_recognition as sr
from brain import ask_brain
from tools import execute_local_tool

engine = pyttsx3.init("sapi5")
engine.setProperty("rate", 175)

def speak(text: str) -> None:
    print(f"Jarvis: {text}")
    engine.say(text)
    engine.runAndWait()

def listen_once(timeout: int = 5, phrase_time_limit: int = 8) -> str:
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        print("Listening...")
        audio = recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
    try:
        text = recognizer.recognize_google(audio)
        print(f"You: {text}")
        return text
    except sr.UnknownValueError:
        return ""
    except sr.RequestError:
        return "Speech service unavailable."

def main() -> None:
    speak("Jarvis online.")
    while True:
        user_text = listen_once()
        if not user_text:
            continue
        if any(w in user_text.lower() for w in ("stop listening", "exit jarvis", "quit")):
            speak("Shutting down.")
            break

        tool_reply = execute_local_tool(user_text)
        speak(tool_reply if tool_reply else ask_brain(user_text))

if __name__ == "__main__":
    main()
