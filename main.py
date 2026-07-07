responses = {
    "hello": "Hi there! How can I help you today?",
    "hi": "Hey! What's up?",
    "how are you": "I'm just a bunch of if-else logic, but I'm doing great!",
    "what is your name": "I'm RuleBot, your friendly rule-based assistant.",
    "what can you do": "I can respond to a few predefined commands. Try 'help' to see them.",
    "help": "Try: hello, how are you, what is your name, what can you do, bye",
    "bye": "Goodbye! Have a great day!",
    "exit": "Goodbye! Have a great day!",
    "quit": "Goodbye! Have a great day!",
}

DEFAULT_RESPONSE = "I do not understand that yet. Type 'help' to see what I can do."

EXIT_COMMANDS = {"bye", "exit", "quit"}


def sanitize(raw_input: str) -> str:
    return raw_input.lower().strip()


def get_response(user_input: str) -> str:
    return responses.get(user_input, DEFAULT_RESPONSE)


def run_chatbot():
    print("RuleBot: Hello! I'm your rule-based chatbot. Type 'bye' to exit.")

    while True:
        raw_input_text = input("You: ")
        user_input = sanitize(raw_input_text)

        if user_input in EXIT_COMMANDS:
            print(f"RuleBot: {get_response(user_input)}")
            break

        reply = get_response(user_input)
        print(f"RuleBot: {reply}")


if __name__ == "__main__":
    run_chatbot()