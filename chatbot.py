print("🤖 Chatbot: Hello! I am your rule-based chatbot.")
print("Type 'bye' to exit.\n")

while True:
    user = input("You: ").lower()

    # Greeting
    if "hello" in user:
        print("Chatbot: Hi! How can I help you?")

    # Name question
    elif "your name" in user:
        print("Chatbot: I am RuleBot, your assistant.")

    # How are you
    elif "how are you" in user:
        print("Chatbot: I'm good 😊 What about you?")

    # Time feature (static response)
    elif "time" in user:
        print("Chatbot: I don't know real-time, but it's always a good time to learn!")

    # Help feature
    elif "help" in user:
        print("Chatbot: I can answer greetings, name, time, and simple questions.")

    # Goodbye
    elif "bye" in user:
        print("Chatbot: Goodbye! Have a nice day 👋")
        break

    # Default response
    else:
        print("Chatbot: Sorry, I didn't understand that. Try asking something else.")