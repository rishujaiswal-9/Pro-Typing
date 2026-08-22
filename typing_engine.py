import time
import difflib

from word_generator import WordGenerator


class TypingEngine:

    def __init__(self):

        self.word_generator = WordGenerator()

        self.test_running = False
        self.start_time = None
        self.target_text = ""

    def set_difficulty(self, difficulty):

        self.word_generator.set_difficulty(
            difficulty
        )

    def start_test(self):

        self.target_text = (
            self.word_generator.generate_text()
        )

        self.start_time = time.time()

        self.test_running = True

        return self.target_text

    def finish_test(self, typed_text):

        if not self.test_running:
            return None

        elapsed = (
            time.time()
            - self.start_time
        )

        if elapsed <= 0:
            elapsed = 0.001

        minutes = elapsed / 60

        characters = len(typed_text)

        wpm = (
            characters / 5
        ) / minutes

        matcher = difflib.SequenceMatcher(
            None,
            self.target_text,
            typed_text
        )

        accuracy = (
            matcher.ratio()
            * 100
        )

        self.test_running = False

        return {
            "wpm": wpm,
            "accuracy": accuracy,
            "time": elapsed
        }

    def get_elapsed_time(self):

        if not self.test_running:
            return 0

        return (
            time.time()
            - self.start_time
        )