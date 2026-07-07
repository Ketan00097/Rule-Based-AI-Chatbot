"""
RuleBot - A friendly, rule-based command-line chatbot.

An upgraded version of the classic dictionary-lookup chatbot:
- Colorful, boxed terminal output
- Keyword-based fuzzy matching (understands phrases, not just exact input)
- More topics: jokes, time, thanks, compliments, small talk
- Typing effect for a livelier feel
- Conversation history you can review mid-chat
"""

import random
import re
import sys
import time
from datetime import datetime


class Colors:
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    CYAN = "\033[36m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    MAGENTA = "\033[35m"
    BLUE = "\033[34m"
    RED = "\033[31m"


KNOWLEDGE_BASE = {
    ("hello", "hi", "hey", "yo", "greetings"): [
        "Hi there! How can I help you today?",
        "Hey! What's up?",
        "Hello! Great to see you.",
    ],
    ("how are you", "how's it going", "how are you doing"): [
        "I'm just a bunch of if-else logic, but I'm doing great!",
        "Running smoothly on rules and logic. Thanks for asking!",
    ],
    ("your name", "who are you"): [
        "I'm RuleBot, your friendly rule-based assistant.",
    ],
    ("what can you do", "your abilities", "help me"): [
        "I can chat about a few topics: greetings, jokes, the time, and more. Type 'help' to see all commands.",
    ],
    ("joke", "make me laugh", "funny"): [
        "Why do programmers prefer dark mode? Because light attracts bugs!",
        "I told my computer I needed a break, and it froze.",
        "There are 10 types of people: those who understand binary and those who don't.",
    ],
    ("time", "what time is it", "current time"): [
        "__TIME__",
    ],
    ("thanks", "thank you", "appreciate it"): [
        "You're welcome!",
        "Anytime! Happy to help.",
        "No problem at all!",
    ],
    ("good bot", "you are great", "well done", "nice job"): [
        "Aw, thank you! You're pretty great yourself.",
    ],
    ("bad bot", "you are bad", "you are dumb"): [
        "Sorry to hear that! I'm still learning the rules.",
    ],
    ("weather",): [
        "I can't check live weather yet, but I hope it's sunny where you are!",
    ],
}

EXACT_COMMANDS = {"help", "history", "clear"}
EXIT_COMMANDS = {"bye", "exit", "quit"}

DEFAULT_RESPONSES = [
    "I do not understand that yet. Type 'help' to see what I can do.",
    "Hmm, I'm not familiar with that one. Try 'help' for a list of topics.",
    "I don't have a rule for that yet — but I'm always learning!",
]


class RuleBot:
    def __init__(self):
        self.history = []

    @staticmethod
    def sanitize(raw_input: str) -> str:
        return raw_input.lower().strip()

    @staticmethod
    def _contains_phrase(text: str, phrase: str) -> bool:
        pattern = r"(?<!\w)" + re.escape(phrase) + r"(?!\w)"
        return re.search(pattern, text) is not None

    def get_response(self, user_input: str) -> str:
        for phrases, responses in KNOWLEDGE_BASE.items():
            for phrase in phrases:
                if self._contains_phrase(user_input, phrase):
                    reply = random.choice(responses)
                    if reply == "__TIME__":
                        return f"The current time is {datetime.now().strftime('%I:%M %p')}."
                    return reply

        return random.choice(DEFAULT_RESPONSES)

    def record(self, speaker: str, message: str):
        self.history.append((speaker, message))

    def print_history(self):
        if not self.history:
            print(f"{Colors.DIM}No conversation yet.{Colors.RESET}")
            return
        print(f"{Colors.BOLD}--- Conversation history ---{Colors.RESET}")
        for speaker, message in self.history:
            color = Colors.GREEN if speaker == "You" else Colors.CYAN
            print(f"{color}{speaker}: {Colors.RESET}{message}")
        print(f"{Colors.BOLD}----------------------------{Colors.RESET}")


def type_effect(text: str, delay: float = 0.015):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()


def print_banner():
    banner = f"""
{Colors.CYAN}{Colors.BOLD}╔══════════════════════════════════════════╗
║              🤖  R U L E B O T            ║
╚══════════════════════════════════════════╝{Colors.RESET}
{Colors.DIM}A friendly rule-based chatbot — no ML, just logic.
Type 'help' for commands, 'bye' to exit.{Colors.RESET}
"""
    print(banner)


def print_help():
    print(f"""{Colors.YELLOW}{Colors.BOLD}Here's what I can chat about:{Colors.RESET}
  {Colors.GREEN}•{Colors.RESET} Greetings         → hello, hi, hey
  {Colors.GREEN}•{Colors.RESET} Small talk        → how are you, your name, what can you do
  {Colors.GREEN}•{Colors.RESET} Fun               → tell me a joke
  {Colors.GREEN}•{Colors.RESET} Utility           → what time is it
  {Colors.GREEN}•{Colors.RESET} Politeness        → thanks, good bot
  {Colors.GREEN}•{Colors.RESET} Commands          → help, history, clear, bye/exit/quit
""")


def print_bot_reply(reply: str, animate: bool = True):
    prefix = f"{Colors.CYAN}{Colors.BOLD}RuleBot:{Colors.RESET} "
    sys.stdout.write(prefix)
    if animate:
        type_effect(reply)
    else:
        print(reply)


def run_chatbot():
    bot = RuleBot()
    print_banner()

    while True:
        try:
            raw_input_text = input(f"{Colors.GREEN}{Colors.BOLD}You:{Colors.RESET} ")
        except (EOFError, KeyboardInterrupt):
            print()
            print_bot_reply("Goodbye! Have a great day!")
            break

        user_input = bot.sanitize(raw_input_text)
        if not user_input:
            continue

        bot.record("You", raw_input_text)

        if user_input in EXIT_COMMANDS:
            farewell = "Goodbye! Have a great day!"
            print_bot_reply(farewell)
            bot.record("RuleBot", farewell)
            break

        if user_input == "help":
            print_help()
            continue

        if user_input == "history":
            bot.print_history()
            continue

        if user_input == "clear":
            print("\033c", end="")
            print_banner()
            continue

        reply = bot.get_response(user_input)
        print_bot_reply(reply)
        bot.record("RuleBot", reply)


if __name__ == "__main__":
    run_chatbot()
