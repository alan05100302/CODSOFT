print("Welcome to the Chatbot!")
print("Type 'bye' to exit.")

while True:
    user_input = input("You: ").lower()

    if user_input == "hi" or user_input == "hello":
        print("Bot: Hello! How can I help you?")

    elif "name" in user_input:
        print("Bot: My name is RuleBot.")

    elif "help" in user_input:
        print("Bot: I can answer simple questions like name, time, and greetings.")

    elif "time" in user_input:
        from datetime import datetime
        current_time = datetime.now().strftime("%H:%M")
        print("Bot: Current time is", current_time)

    elif "date" in user_input:
        from datetime import date
        today = date.today()
        print("Bot: Today's date is", today)

    elif "how are you" in user_input:
        print("Bot: I am doing great 😊")

    elif user_input == "bye":
        print("Bot: Goodbye! Have a nice day.")
        break

    else:
        print("Bot: Sorry, I don't understand.")
