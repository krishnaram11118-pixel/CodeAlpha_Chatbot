"""
CodeAlpha - Python Programming Internship
Task 4: Basic Chatbot

A simple rule-based chatbot that responds to predefined user inputs
like greetings, small talk, and farewells.

Concepts used: if-elif, functions, loops, input/output
"""

import random

# Predefined responses for different types of user input
GREETING_INPUTS = ["hello", "hi", "hey", "hii", "helo"]
GREETING_RESPONSES = ["Hi there!", "Hello!", "Hey! How can I help you?"]

WELLBEING_INPUTS = ["how are you", "how are you doing", "how's it going"]
WELLBEING_RESPONSES = ["I'm fine, thanks! How about you?", "Doing great, thanks for asking!"]

NAME_INPUTS = ["what is your name", "who are you", "your name"]
NAME_RESPONSES = ["I'm ChatBot, your friendly Python assistant!", "You can call me ChatBot."]

THANKS_INPUTS = ["thanks", "thank you", "thx"]
THANKS_RESPONSES = ["You're welcome!", "No problem at all!", "Anytime!"]

HELP_INPUTS = ["help", "what can you do"]
HELP_RESPONSES = [
    "I can chat with you! Try saying hello, asking how I am, or asking my name."
]

FAREWELL_INPUTS = ["bye", "goodbye", "see you", "exit", "quit"]
FAREWELL_RESPONSES = ["Goodbye! Have a great day!", "Bye! Take care!", "See you soon!"]


def get_response(user_input):
    """Return a chatbot response based on simple keyword matching."""
    text = user_input.lower().strip()

    if any(word in text for word in FAREWELL_INPUTS):
        return random.choice(FAREWELL_RESPONSES), True  # True = end conversation

    elif any(word in text for word in GREETING_INPUTS):
        return random.choice(GREETING_RESPONSES), False

    elif any(word in text for word in WELLBEING_INPUTS):
        return random.choice(WELLBEING_RESPONSES), False

    elif any(word in text for word in NAME_INPUTS):
        return random.choice(NAME_RESPONSES), False

    elif any(word in text for word in THANKS_INPUTS):
        return random.choice(THANKS_RESPONSES), False

    elif any(word in text for word in HELP_INPUTS):
        return random.choice(HELP_RESPONSES), False

    else:
        return "Sorry, I didn't understand that. Try saying 'help' to see what I can do.", False


def chat():
    print("=" * 45)
    print(" Welcome to ChatBot! (type 'bye' to exit)")
    print("=" * 45)

    while True:
        user_input = input("\nYou: ").strip()

        if not user_input:
            print("Bot: Please type something.")
            continue

        response, should_exit = get_response(user_input)
        print(f"Bot: {response}")

        if should_exit:
            break


if __name__ == "__main__":
    chat()