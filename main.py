def speak(text):
    print("JARVIS:", text)

    try:
        engine.stop()
        engine.say(text)
        engine.runAndWait()
        print("Speech executed successfully")

    except Exception as e:
        print("Voice Error:", e)
        
speak("Hello, I am Jarvis.")
speak("Voice testing is successful.")