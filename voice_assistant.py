
import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser

# Initialize Text-to-Speech
engine = pyttsx3.init()

engine.setProperty("rate", 170)
engine.setProperty("volume", 1.0)


# Assistant speaks
def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()


# Capture voice input
def listen():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("\nListening...")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)

        try:
            audio = recognizer.listen(
                source, timeout=5, phrase_time_limit=8
            )

            print("Recognizing...")
            command = recognizer.recognize_google(audio)

            print("You:", command)
            return command.lower()

        except sr.WaitTimeoutError:
            speak("I did not hear anything. Please try again.")
            return ""

        except sr.UnknownValueError:
            speak("Sorry, I could not understand. Please repeat.")
            return ""

        except sr.RequestError:
            speak("Speech recognition service is unavailable.")
            return ""

        except Exception as error:
            print("Error:", error)
            speak("Something went wrong. Please try again.")
            return ""


# Process voice commands
def process_command(command):

    if not command:
        return True

    # Greeting
    if "hello" in command or "hi" in command:
        speak("Hello! How can I help you?")

    # Current time
    elif "time" in command:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        speak("The current time is " + current_time)

    # Current date
    elif "date" in command:
        current_date = datetime.datetime.now().strftime("%d %B %Y")
        speak("Today's date is " + current_date)

    # Web search
    elif "search" in command:
        topic = command.replace("search", "", 1).strip()

        if topic:
            speak("Searching for " + topic)
            url = "https://www.google.com/search?q=" + topic.replace(" ", "+")
            webbrowser.open(url)
        else:
            speak("Please tell me what you want to search.")

    # Exit assistant
    elif "exit" in command or "stop" in command or "goodbye" in command:
        speak("Goodbye! Have a nice day.")
        return False

    # Unknown command
    else:
        speak("Sorry, this command is not available. Please try again.")

    return True


# Main function
def main():
    speak("Hello! I am your Python voice assistant.")
    speak("How can I help you today?")

    running = True

    while running:
        command = listen()
        running = process_command(command)


if __name__ == "__main__":
    main()
