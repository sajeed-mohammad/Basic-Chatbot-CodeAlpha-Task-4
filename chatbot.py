# Basic Rule-Based Chatbot



def chatbot_response(user_input):
    """Return a predefined response based on user input."""

    user_input = user_input.lower().strip()

    if user_input in ["hello", "hi", "hey"]:
        return "Hi! Nice to meet you!"

    elif user_input == "how are you":
        return "I'm fine, thanks! How are you?"

    elif user_input in ["what is your name", "what's your name"]:
        return "I'm a simple Python chatbot."

    elif user_input == "help":
        return (
            "You can say: hello, how are you, "
            "what is your name, or bye."
        )

    elif user_input in ["bye", "exit", "quit"]:
        return "Goodbye! Have a great day!"

    else:
        return "Sorry, I don't understand that. Try typing 'help'."


def main():
    """Run the chatbot conversation."""

    print("=" * 45)
    print("          BASIC CHATBOT")
    print("=" * 45)
    print("Type 'help' to see available commands.")
    print("Type 'bye' to exit the chatbot.")

    while True:
        user_input = input("\nYou: ")

        response = chatbot_response(user_input)

        print(f"Bot: {response}")

        if user_input.lower().strip() in ["bye", "exit", "quit"]:
            break

    print("\nChatbot session ended.")


if __name__ == "__main__":
    main()