"""A small, interactive console Hangman game."""

import random


WORDS = (
    "python",
    "hangman",
    "console",
    "gallows",
    "keyboard",
    "programming",
)

HANGMAN_STAGES = (
    (
        " +---+\n"
        " |   |\n"
        "     |\n"
        "     |\n"
        "     |\n"
        "=======\n"
    ),
    (
        " +---+\n"
        " |   |\n"
        " O   |\n"
        "     |\n"
        "     |\n"
        "=======\n"
    ),
    (
        " +---+\n"
        " |   |\n"
        " O   |\n"
        " |   |\n"
        "     |\n"
        "=======\n"
    ),
    (
        " +---+\n"
        " |   |\n"
        " O   |\n"
        "/|   |\n"
        "     |\n"
        "=======\n"
    ),
    (
        " +---+\n"
        " |   |\n"
        " O   |\n"
        "/|\\  |\n"
        "     |\n"
        "=======\n"
    ),
    (
        " +---+\n"
        " |   |\n"
        " O   |\n"
        "/|\\  |\n"
        "/    |\n"
        "=======\n"
    ),
    (
        " +---+\n"
        " |   |\n"
        " O   |\n"
        "/|\\  |\n"
        "/ \\  |\n"
        "=======\n"
    ),
)

MAX_ATTEMPTS = len(HANGMAN_STAGES) - 1


def display_word(secret_word, guessed_letters):
    """Return the word with unguessed letters hidden."""
    return " ".join(
        letter if letter in guessed_letters else "_" for letter in secret_word
    )


def play_game(secret_word=None, input_fn=None, print_fn=None):
    """Run one game and return True if the player wins."""
    if secret_word is None:
        secret_word = random.choice(WORDS)
    if input_fn is None:
        input_fn = input
    if print_fn is None:
        print_fn = print

    secret_word = secret_word.lower()
    guessed_letters = set()
    incorrect_guesses = 0

    while incorrect_guesses < MAX_ATTEMPTS:
        print_fn(HANGMAN_STAGES[incorrect_guesses])
        print_fn(f"Word: {display_word(secret_word, guessed_letters)}")
        print_fn(f"Guessed letters: {' '.join(sorted(guessed_letters)) or '(none)'}")
        print_fn(f"Incorrect guesses remaining: {MAX_ATTEMPTS - incorrect_guesses}")

        guess = input_fn("Guess a letter: ").strip().lower()
        if len(guess) != 1 or not guess.isalpha() or not guess.isascii():
            print_fn("Please enter a single letter from A to Z.")
            continue
        if guess in guessed_letters:
            print_fn(f"You already guessed '{guess}'. Try a different letter.")
            continue

        guessed_letters.add(guess)
        if guess not in secret_word:
            incorrect_guesses += 1
            print_fn(f"Sorry, '{guess}' is not in the word.")
        else:
            print_fn(f"Good guess! '{guess}' is in the word.")

        if all(letter in guessed_letters for letter in secret_word):
            print_fn(f"You win! The word was '{secret_word}'.")
            return True

    print_fn(HANGMAN_STAGES[MAX_ATTEMPTS])
    print_fn(f"Game over! The word was '{secret_word}'.")
    return False


def main():
    print_fn = print
    print_fn("Welcome to Hangman! Guess the word one letter at a time.")
    play_game()


if __name__ == "__main__":
    main()
