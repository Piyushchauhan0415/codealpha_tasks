"""Very small rule-based chatbot (CLI).

Responds to a few simple phrases and demonstrates modular structure.
"""
import random


RESPONSES = {
    "hello": ["Hi!", "Hello!", "Hey there!"],
    "how are you": ["I'm a simple bot, but I'm doing fine!", "Doing well — thanks for asking."],
    "bye": ["Goodbye!", "See you later!", "Bye!"] ,
    "thanks": ["You're welcome!", "No problem!"]
}


def normalize(text: str) -> str:
    return text.strip().lower()


def get_response(text: str) -> str:
    n = normalize(text)
    # direct key matches
    for key in RESPONSES:
        if key in n:
            return random.choice(RESPONSES[key])
    # fallback
    return "I don't understand that yet. Try 'hello', 'how are you', or 'bye'."


def chat_loop() -> None:
    print("Simple Chatbot — type messages, 'quit' to exit.")
    while True:
        msg = input("You: ")
        if normalize(msg) in ("quit", "exit"):
            print("Bot: Goodbye!")
            return
        print("Bot:", get_response(msg))


if __name__ == "__main__":
    chat_loop()
