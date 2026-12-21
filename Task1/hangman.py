import os
import random

HANGMAN_STAGES = [
    """
       +---+
       |   |
           |
           |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
           |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
       |   |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|   |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|\\  |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|\\  |
      /    |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|\\  |
      / \\  |
           |
    =========
    """,
]

DEFAULT_WORDS = [
    "PYTHON",
    "PANTHEON",
    "ALGORITHM",
    "TERMINAL",
    "VARIABLE",
    "FUNCTION",
    "DATABASE",
    "KEYBOARD",
    "DEVELOPER",
    "FRAMEWORK",
]

def load_words(filename="words.txt", min_length=5):
    """Loads words from a file if available, otherwise uses the default list."""
    if os.path.exists(filename):
        with open(filename, "r", encoding="utf-8") as file:
            words = [
                line.strip().upper()
                for line in file
                if line.strip().isalpha() and len(line.strip()) >= min_length
            ]
        if words:
            return words
    return DEFAULT_WORDS

def get_masked_word(secret_word, correct_letters):
    """Returns the word with unguessed letters replaced by underscores."""
    return " ".join(
        letter if letter in correct_letters else "_" for letter in secret_word
    )

def play_hangman():
    words = load_words()
    secret_word = random.choice(words)

    correct_letters = set()
    guessed_letters = set()
    mistakes = 0
    max_mistakes = len(HANGMAN_STAGES) - 1  # 6 attempts

    print("=== WELCOME TO HANGMAN ===")

    while mistakes < max_mistakes:
        print(HANGMAN_STAGES[mistakes])
        print(f"Word:    {get_masked_word(secret_word, correct_letters)}")
        print(f"Guessed: {', '.join(sorted(guessed_letters)) or 'None'}")
        print(f"Lives:   {max_mistakes - mistakes} remaining\n")

        if all(letter in correct_letters for letter in secret_word):
            print(f"Congratulations! You guessed the word: {secret_word}")
            return

        guess = input("Guess a letter: ").strip().upper()

        if len(guess) != 1 or not guess.isalpha():
            print("-> Invalid input. Please enter a single alphabetical letter.\n")
            continue

        if guess in guessed_letters:
            print(f"-> You already guessed '{guess}'. No penalty applied!\n")
            continue

        guessed_letters.add(guess)

        if guess in secret_word:
            correct_letters.add(guess)
            print(f"-> Good job! '{guess}' is in the word.\n")
        else:
            mistakes += 1
            print(f"-> Sorry, '{guess}' is not in the word.\n")

    print(HANGMAN_STAGES[mistakes])
    print(f"Game Over! You ran out of attempts. The word was: {secret_word}")


if __name__ == "__main__":
    while True:
        play_hangman()
        again = input("\nWould you like to play again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break