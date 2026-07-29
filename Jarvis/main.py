import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibaray 
import requests
from google import genai
from google.genai import types
from gtts import gTTS
import pygame
import os


recognizer = sr.Recognizer()
engine = pyttsx3.init()

def speak_old(text):
    engine.say(text)
    engine.runAndWait()
    
def speak(text):
    tts = gTTS(text=text, lang="en")
    tts.save("temp.mp3")

    # Initialize mixer only once
    if not pygame.mixer.get_init():
        pygame.mixer.init()

    # Stop any previous playback
    pygame.mixer.music.stop()

    # Load the MP3 file
    pygame.mixer.music.load("temp.mp3")

    # Play it
    pygame.mixer.music.play()

    # Wait until playback finishes
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)

    pygame.mixer.music.unload()

    if os.path.exists("temp.mp3"):
        os.remove("temp.mp3")
        
# newsapi key
newskey = "//"

# AI Function
def aiProcess(command):

        client = genai.Client(api_key="/")

        response = client.models.generate_content(
            model="gemini-3.6-flash",
            contents=f"What is {command}",
            config=types.GenerateContentConfig(
            system_instruction="You are Jarvis, a helpful Virtual assistant. Skilled in general Tasks like Alexa and Google Cloud. Give short responses please"
            ))
        return response.text
        # return speak(response.text)
        



def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
    elif "open tiktok" in c.lower():
        webbrowser.open("https://tiktok.com")
    elif "open github" in c.lower():
        webbrowser.open("https://github.com")
    elif "open linkedin" in c.lower():
        webbrowser.open("https://linkedin.com")
    elif "open whatsapp" in c.lower():
        webbrowser.open("https://web.whatsapp.com/")
        
    elif c.lower().startswith("play "):
        song = c.lower().replace("play ", "").strip()
        if song in musicLibaray.music: # type: ignore
            webbrowser.open(musicLibaray.music[song]) # type: ignore
        else:
            speak("Song not found.")
            
    elif "news" in c.lower():
        r = requests.get(f"https://newsapi.org/v2/top-headlines?country=pk&apiKey={newskey}")
        if r.status_code == 200:
            data = r.json()
            articles = data.get("articles",[])
            
            for article in articles:
                speak(article["title"])
                
    else:
        # let openai handle the request
        output = aiProcess(c)
        speak(output)
        
        
if __name__ == "__main__":
    speak("Initializing Jarvis....")
    while True:
        # Listen for the wake word "Jarvis"
            # obtain audio from the microphone

            r = sr.Recognizer()
                
            print("Recognizing...")
            try:  
                with sr.Microphone() as source:
                    print("Listening...")
                    audio = r.listen(source,timeout=2,phrase_time_limit=2)
                word = r.recognize_google(audio)
                # print(command)
                if (word.lower() == "jarvis"):
                    # speak("Ya")
                    engine.say("Ya, Sayyam ....")
                    engine.runAndWait()
                # Listen for command
                with sr.Microphone() as source:
                    print("Jarvis Active...")
        
                    audio = r.listen(source,timeout=5,phrase_time_limit=5)
                    command = r.recognize_google(audio)
                    
                    processCommand(command)
                
            except Exception as e:
                print(f"Error: {e}")
            
            
            
            