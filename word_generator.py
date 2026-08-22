import random

from config import (
    CONSONANTS,
    VOWELS,
    DIFFICULTY_SETTINGS,
    WORD_COUNT
)


class WordGenerator:

    def __init__(self, difficulty="Easy"):
        self.difficulty = difficulty

    def set_difficulty(self, difficulty):
        self.difficulty = difficulty

    def generate_word(self):

        settings = DIFFICULTY_SETTINGS[
            self.difficulty
        ]

        length = random.randint(
            settings["min_length"],
            settings["max_length"]
        )

        word = ""

        use_consonant = random.choice(
            [True, False]
        )

        for _ in range(length):

            if use_consonant:
                word += random.choice(
                    CONSONANTS
                )
            else:
                word += random.choice(
                    VOWELS
                )

            use_consonant = not use_consonant

        word = self.apply_capitalization(
            word,
            settings["capitalization"]
        )

        return word

    def apply_capitalization(
        self,
        word,
        capitalization
    ):

        if capitalization == "lower":
            return word.lower()

        if capitalization == "first":

            return (
                word[0].upper()
                + word[1:].lower()
            )

        if capitalization == "random":

            result = ""

            for character in word:

                if random.choice([True, False]):
                    result += character.upper()
                else:
                    result += character.lower()

            return result

        return word.lower()

    def generate_text(self):

        words = []

        for _ in range(WORD_COUNT):
            words.append(
                self.generate_word()
            )

        random.shuffle(words)

        return " ".join(words)