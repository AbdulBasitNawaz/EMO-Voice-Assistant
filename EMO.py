import openai
import speech_recognition as sr
import pyttsx3
import sys

r = sr.Recognizer()
engine = pyttsx3.init() # TTS

openai.api_key = "API_KEY_HERE"
current_persona = "EMO"

INSTRUCTION = (
    "Speak in a playful, casual tone. "
    "Keep replies short, friendly, sometimes with emojis or fun expressions."
)

while True:
    with sr.Microphone() as source: # EMO VIA BLUETOOTH TAKING INPUT | WORKING IS IN PROGRESS
        print("Say something...")
        audio = r.listen(source)

    try:
        text = r.recognize_google(audio)
        text = text.lower().strip()
        print("You said:", text)

        if text in ["quit", "exit"]:
            engine.say("Goodbye!")
            engine.runAndWait()
            sys.exit()

        if text.startswith("emo"):
            current_persona = "EMO"
            text = text.replace("emo", "", 1).strip()
            print("Persona switched to EMO")

            INSTRUCTION = (
                "Speak in a playful, casual tone."
                "Keep replies short, friendly, sometimes with emojis or fun expressions."
            )

        elif text.startswith("emusinio"):
            current_persona = "EMUSINIO"
            text = text.replace("emusinio", "", 1).strip()
            print("Persona switched to EMUSINIO")

            INSTRUCTION = (
                "Speak in a wise, formal, and calm tone."
                "Use full sentences, no emojis, and sound like a mentor."
            )

        # Add persona context to OpenAI prompt
        messages = [
            {
                "role": "system",
                "content": (
                    f"You are {current_persona}. {INSTRUCTION} "
                    "If the user is asking to quit/exit/end/stop, "
                    "no matter how they phrase it, reply ONLY with the word 'QUIT'. "
                    "Otherwise, reply in your normal persona style."
                )
            },
            {
                "role": "user", 
                "content": text
            }
        ]

        # OpenAI Response
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=messages
        )

        reply = response["choices"][0]["message"]["content"]
        print(f"{current_persona}:", reply)

    
        if reply.strip() == "QUIT":
            engine.say("Goodbye!")
            engine.runAndWait()
            sys.exit()

        engine.say(reply)   # OUTPUT TO EMO VIA BLUETOOTH, GOES HERE | WORKING IS IN PROGRESS
        engine.runAndWait() # WHEN BLUETOOTH WILL ACQUIRE, "AUTOMATIC RECONNECTION" CODE WILL BE IMPLEMENTED

    except Exception as e:
        print("Error:", e)
        engine.say("Sorry, I didn’t catch that.")
        engine.runAndWait()
