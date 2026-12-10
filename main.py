import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary
import requests
from openai import OpenAI


recognizer = sr.Recognizer()
engine = pyttsx3.init()
newsapi = "89410c770d4b4dff9fe3fdbbc1a48616"


def speak(text):
    engine = pyttsx3.init('sapi5')
    engine.setProperty('rate', 170)
    engine.setProperty('volume', 1.0)

    engine.say(text)
    engine.runAndWait()
    engine.stop()

def aiProcess(command):
  client = OpenAI(
  api_key="<your api key>",
 )

  completion = client.chat.completions.create(
    model="gpt-5.5",
    messages=[

      {
        "role": "system",
        "content": "You are a virtual assistant named jarvis skilled in general tasks like alexa and google cloud."
      },
      {
        "role": "user",
        "content": command
      }
    ]
  )

# Print the AI's reply
  return completion.choices[0].message.content


def processCommand(c):
  if "open google" in c.lower():
    webbrowser.open("https://google.com")
  elif "open youtube" in c.lower():
    webbrowser.open("https://youtube.com")
  elif "open linkedin" in c.lower():
    webbrowser.open("https://linkedin.com")
  elif c.lower().startswith("play "):
    song = c.lower().split(" ")[1]
    link = musicLibrary.music[song]
    webbrowser.open(link)
  elif "news" in c.lower():
    r = requests.get(f"https://newsapi.org/v2/top-headlines?country=us&apiKey={newsapi}")
    if r.status_code == 200:
     data = r.json()
     articles = data["articles"]

     for article in articles:
       speak(article["title"])

    else:
     #let openai handle the request
     output = aiProcess(c)
     speak(output)
     





if __name__ == "__main__":
  speak("Initializing Jarvis....")

  while True:
    r = sr.Recognizer()
    print("recognizing...")

    try:
      with sr.Microphone() as source:
        print("Listening...")
        audio = r.listen(source, timeout=2, phrase_time_limit=1)

      word = r.recognize_google(audio)
      print("You said:", word)

      if(word.lower() == "jarvis"):
        print("Wake word detected!")
        speak("Yaaaaaa")


        # Listen for command
        with sr.Microphone() as source:
          print("Jarvis Active...")
          audio = recognizer.listen(source)

        command = recognizer.recognize_google(audio)

        processCommand(command)

    except Exception as e:
      print("Error; {0}".format(e))


  #Listen for the wake word jarvis
