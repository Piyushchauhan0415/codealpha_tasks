"""Simple text-based Hangman game.

Usage: run this file with Python. It will prompt for letter guesses in the console.
"""
from typing import List
import random


WORD_LIST: List[str] = [
    "python",
    "hangman",
    "developer",
    "testing",
    "keyboard",
]


def choose_word() -> str:
    """Return a random word from the predefined list."""
    return random.choice(WORD_LIST)


def display_progress(word: str, correct_letters: set) -> str:
    """Return the display string for the current progress, e.g. '_ y t h o n'."""
    return " ".join([c if c in correct_letters else "_" for c in word])


def play_hangman(max_incorrect: int = 6) -> None:
    """Run the interactive hangman game in the console.

    Args:
        max_incorrect: maximum number of incorrect guesses allowed.
    """
    word = choose_word()
    correct_letters = set()
    guessed_letters = set()
    incorrect = 0

    print("Welcome to Hangman!")
    # Game loop
    while True:
        print("\nWord:", display_progress(word, correct_letters))
        print(f"Incorrect guesses left: {max_incorrect - incorrect}")
        guess = input("Enter a letter (or 'quit' to exit): ").strip().lower()
        if guess == "quit":
            print("Thanks for playing — goodbye!")
            return
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single alphabet letter.")
            continue
        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue

        guessed_letters.add(guess)
        if guess in word:
            correct_letters.add(guess)
            print("Good guess!")
        else:
            incorrect += 1
            print("Nope.")

        # Win condition
        if all(c in correct_letters for c in word):
            print("\nCongratulations — you guessed the word:", word)
            return

        # Lose condition
        if incorrect >= max_incorrect:
            print(f"\nYou've run out of guesses. The word was: {word}")
            return


if __name__ == "__main__":
    play_hangman()
