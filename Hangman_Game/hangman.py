import random
from pathlib import Path

BASE_DIR = Path(_file).resolve().parent if "file_" in globals() else Path.cwd()

for candidate_name in ("google-10000-english-no-swears.txt", "10000 english no swears.txt"):
    candidate_path = BASE_DIR / candidate_name
    if candidate_path.exists():
        WORD_FILE = candidate_path
        break
else:
    WORD_FILE = BASE_DIR / "google-10000-english-no-swears.txt"
MAX_MISTAKES = 6

# 7 stages: index 0 = 0 mistakes, index 6 = 6 mistakes (game over)
HANGMAN_STAGES = [
    """
       ------
       |    |
       |
       |
       |
       |
    ---------
    """,
    """
       ------
       |    |
       |    O
       |
       |
       |
    ---------
    """,
    """
       ------
       |    |
       |    O
       |    |
       |
       |
    ---------
    """,
    """
       ------
       |    |
       |    O
       |   /|
       |
       |
    ---------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |
       |
    ---------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |   /
       |
    ---------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |   / \\
       |
    ---------
    """,
]


def load_words(file_path=WORD_FILE):
    if not file_path.exists():
        raise FileNotFoundError(f"Word list file not found: {file_path}")

    with file_path.open("r", encoding="utf-8") as file:
        words = [
            line.strip().lower()
            for line in file
            if line.strip() and line.strip().isalpha()
        ]

    if not words:
        raise ValueError(f"No valid alphabetic words found in: {file_path}")

    return words


def choose_word(word_list):
    return random.choice(word_list)


def format_masked_word(secret_word, correct_guesses):
    return " ".join(
        letter.upper() if letter in correct_guesses else "_"
        for letter in secret_word
    )


def get_valid_guess(guessed_letters):
    while True:
        guess = input("Enter a letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single alphabetic letter (a-z).")
            continue

        if guess in guessed_letters:
            print(f"You already guessed '{guess.upper()}'. Try another letter.")
            continue

        return guess


def play_hangman():
    words = load_words()
    secret_word = choose_word(words)
    word_letters = set(secret_word)
    correct_guesses = set()
    guessed_letters = set()
    mistakes = 0

    print("=== Welcome to Hangman ===")

    while mistakes < MAX_MISTAKES and not word_letters.issubset(correct_guesses):
        print(HANGMAN_STAGES[mistakes])
        print("Word:", format_masked_word(secret_word, correct_guesses))
        print(f"Mistakes: {mistakes}/{MAX_MISTAKES}")
        print(
            "Guessed letters:",
            ", ".join(sorted(letter.upper() for letter in guessed_letters)) or "None",
        )

        guess = get_valid_guess(guessed_letters)
        guessed_letters.add(guess)

        if guess in word_letters:
            correct_guesses.add(guess)
            print(f"Good guess! '{guess.upper()}' is in the word.")
        else:
            mistakes += 1
            print(f"Wrong guess! '{guess.upper()}' is not in the word.")

    print(HANGMAN_STAGES[mistakes])
    if word_letters.issubset(correct_guesses):
        print(f"Congratulations! You guessed the word: {secret_word.upper()}")
    else:
        print(f"Game Over! The word was: {secret_word.upper()}")


if __name__== "__main__":
    play_hangman()