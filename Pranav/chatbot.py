"""A simple rule-based command-line chatbot."""

import random
import re
from datetime import datetime

RULES = [
    (r"\b(hi|hello|hey)\b", ["Hello! How can I help you?", "Hi there!", "Hey! What's up?"]),
    (r"\b(how are you|how r u)\b", ["I'm doing well, thanks for asking!", "All good. How about you?"]),
    (r"\b(your name|who are you)\b", ["I'm Pranav's chatbot."]),
    (r"\b(thanks|thank you)\b", ["You're welcome!", "Happy to help."]),
    (r"\bhelp\b", ["Try: hello, what's your name, what time is it, or bye."]),
]
FALLBACKS = ["I don't understand that yet. Type 'help' for ideas.", "Can you rephrase that?"]
EXIT_WORDS = {"bye", "exit", "quit"}


def reply(message: str) -> str:
    text = message.lower().strip()
    if re.search(r"\b(time|clock)\b", text):
        return "It is " + datetime.now().strftime("%H:%M:%S") + "."
    if re.search(r"\b(date|today)\b", text):
        return "Today is " + datetime.now().strftime("%A, %d %B %Y") + "."
    for pattern, answers in RULES:
        if re.search(pattern, text):
            return random.choice(answers)
    return random.choice(FALLBACKS)


def main() -> None:
    print("Chatbot ready. Type 'bye' to exit.")
    while True:
        try:
            user = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if not user:
            continue
        if user.lower() in EXIT_WORDS:
            print("Bot: Goodbye!")
            break
        print("Bot:", reply(user))


if __name__ == "__main__":
    main()
