import unittest

from hangman import MAX_ATTEMPTS, display_word, play_game


class HangmanTests(unittest.TestCase):
    def test_display_word_reveals_only_guessed_letters(self):
        self.assertEqual(display_word("letter", {"e", "t"}), "_ e t t e _")

    def test_repeated_wrong_guess_does_not_consume_another_attempt(self):
        guesses = iter(("z", "z", "a", "b", "c", "d", "e", "f", "g"))
        output = []

        won = play_game(
            "a",
            input_fn=lambda _prompt: next(guesses),
            print_fn=output.append,
        )

        self.assertTrue(won)
        self.assertTrue(any("already guessed" in line for line in output))
        self.assertEqual(
            sum(line.startswith("Incorrect guesses remaining:") for line in output),
            3,
        )

    def test_six_distinct_wrong_guesses_end_the_game(self):
        guesses = iter(("b", "c", "d", "e", "f", "g"))
        output = []

        won = play_game(
            "a",
            input_fn=lambda _prompt: next(guesses),
            print_fn=output.append,
        )

        self.assertFalse(won)
        self.assertIn(f"Game over! The word was 'a'.", output)
        self.assertEqual(
            sum(line.startswith("Incorrect guesses remaining:") for line in output),
            MAX_ATTEMPTS,
        )

    def test_invalid_input_does_not_consume_an_attempt(self):
        guesses = iter(("ab", "1", "a"))
        output = []

        won = play_game(
            "a",
            input_fn=lambda _prompt: next(guesses),
            print_fn=output.append,
        )

        self.assertTrue(won)
        self.assertTrue(any("single letter" in line for line in output))
        remaining = [
            line
            for line in output
            if line.startswith("Incorrect guesses remaining:")
        ]
        self.assertEqual(remaining, ["Incorrect guesses remaining: 6"] * 3)


if __name__ == "__main__":
    unittest.main()
