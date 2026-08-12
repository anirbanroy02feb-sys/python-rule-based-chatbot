import datetime
import random


# -------------------------------
# Rule-Based Chatbot
# -------------------------------

def get_time():
    return datetime.datetime.now().strftime("%I:%M %p")


def get_date():
    return datetime.datetime.now().strftime("%d %B %Y")


def chatbot():
    print("=" * 45)
    print("        🤖 PYTHON CHATBOT")
    print("=" * 45)
    print("Bot: Hello! I am your Python chatbot.")
    print("Bot: Type 'help' to see what I can do.")
    print("Bot: Type 'bye' to exit.\n")

    user_name = None

    while True:
        user_input = input("You: ").lower().strip()

        if not user_input:
            print("Bot: Please type something 😊")
            continue

        # Exit
        if user_input in ["bye", "exit", "quit"]:
            print("Bot: Goodbye! Have a great day 👋")
            break

        # Help
        elif user_input == "help":
            print("""
Bot: I can do these things:
    • Say hello
    • Remember your name
    • Tell the current time
    • Tell today's date
    • Tell jokes
    • Answer simple questions
    • Do basic calculations
    • Say goodbye
""")

        # Greeting
        elif user_input in ["hi", "hello", "hey", "hii", "helo"]:
            print("Bot: Hello! 😊 How are you?")

        # Name
        elif "my name is" in user_input:
            user_name = user_input.replace("my name is", "").strip()

            if user_name:
                print(f"Bot: Nice to meet you, {user_name.title()}! 😄")
            else:
                print("Bot: Please tell me your name.")

        elif "what is my name" in user_input or "do you know my name" in user_input:
            if user_name:
                print(f"Bot: Your name is {user_name.title()} 😊")
            else:
                print("Bot: I don't know your name yet.")

        # Time
        elif "time" in user_input:
            print(f"Bot: The current time is {get_time()} ⏰")

        # Date
        elif "date" in user_input or "today" in user_input:
            print(f"Bot: Today's date is {get_date()} 📅")

        # How are you
        elif "how are you" in user_input:
            print("Bot: I'm doing great! Thanks for asking 😎")

        # Who are you
        elif "who are you" in user_input:
            print("Bot: I am a Rule-Based Chatbot made using Python 🤖")

        # Programming
        elif "python" in user_input:
            print("Bot: Python is a powerful and beginner-friendly programming language 🐍")

        # Jokes
        elif "joke" in user_input:
            jokes = [
                "Why do programmers prefer dark mode? Because light attracts bugs! 😂",
                "Why did the computer go to the doctor? Because it had a virus! 😂",
                "A programmer's favorite place? The foo bar! 😄"
            ]
            print("Bot:", random.choice(jokes))

        # Basic calculations
        elif user_input.startswith("calculate"):
            try:
                expression = user_input.replace("calculate", "").strip()
                result = eval(expression)
                print(f"Bot: Answer = {result}")
            except:
                print("Bot: Sorry, I couldn't calculate that.")

        # Thanks
        elif user_input in ["thanks", "thank you", "thx"]:
            print("Bot: You're welcome! 😊")

        # Unknown command
        else:
            print("Bot: Sorry, I don't understand that yet.")
            print("Bot: Type 'help' to see what I can do.")


# Start chatbot
if __name__ == "__main__":
    chatbot()
