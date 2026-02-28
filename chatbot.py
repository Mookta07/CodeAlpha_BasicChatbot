# Basic Chatbot using Python

print("🤖 Simple Chatbot")
print("Type 'bye' to exit.\n")

while True:
    user_input = input("You: ").lower()

    if user_input == "hello":
        print("Bot: Hi! Nice to meet you 😊")

    elif user_input == "how are you":
        print("Bot: I'm fine, thanks! How can I help you?")

    elif user_input == "what is your name":
        print("Bot: I am a simple Python chatbot.")

    elif user_input == "what can you do":
        print("Bot: I can chat with you and answer simple questions!")

    elif user_input == "bye":
        print("Bot: Goodbye! Have a great day 👋")
        break

    else:
        print("Bot: Sorry, I don't understand that.")
