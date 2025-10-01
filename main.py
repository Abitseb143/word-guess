# main.py
"""
Word Guess (Hangman-lite)
Python 3.x
Run: python main.py
"""

import random
from pathlib import Path

DEFAULT_WORDS = ["python", "variable", "function", "hangman", "developer", "package", "virtual", "iterator", "testing", "database"]

def load_word_bank() -> list[str]:
    """
    If a words.txt file exists (one word per line), use it.
    Otherwise fall back to DEFAULT_WORDS.
    """
    words_file = Path("words.txt")
    if words_file.exists():
        raw = [w.strip().lower() for w in words_file.read_text(encoding="utf-8").splitlines()]
        # keep only alphabetic words with at least 3 letters
        words = [w for w in raw if w.isalpha() and len(w) >= 3]
        if words:
            return words
    return DEFAULT_WORDS

def choose_secret_word(words: list[str]) -> str:
    return random.choice(words)

def print_state(guessed_word: list[str], attempts: int, guessed_letters: set[str]) -> None:
    print("\nCurrent word: " + " ".join(guessed_word))
    print(f"Attempts left: {attempts}")
    if guessed_letters:
        print("Guessed letters: " + " ".join(sorted(guessed_letters)))

def play_one_game(words: list[str], max_attempts: int = 10) -> None:
    word = choose_secret_word(words)
    guessed_word = ["_"] * len(word)
    attempts = max_attempts
    guessed_letters: set[str] = set()

    while attempts > 0:
        print_state(guessed_word, attempts, guessed_letters)
        guess = input("Guess a letter: ").strip().lower()

        # validation
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single A–Z letter.")
            continue
        if guess in guessed_letters:
            print("You already tried that letter. Pick another.")
            continue

        guessed_letters.add(guess)

        if guess in word:
            for i, ch in enumerate(word):
                if ch == guess:
                    guessed_word[i] = guess
            print("Great guess!")
        else:
            attempts -= 1
            print(f"Wrong guess! Attempts left: {attempts}")

        if "_" not in guessed_word:
            print(f"\n🎉 Congratulations! You guessed the word: {word}")
            return

    # out of attempts
    print(f"\n😢 You've run out of attempts! The word was: {word}")

def main() -> None:
    words = load_word_bank()
    print("=== Word Guess ===")
    while True:
        play_one_game(words)
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break

if __name__ == "__main__":
    main()
