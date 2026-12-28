import contextlib
import io
import unittest
from unittest.mock import patch

from quiz import QUESTIONS, run_quiz


class RunQuizTests(unittest.TestCase):
    def run_with_answers(self, answers):
        output = io.StringIO()
        with patch("builtins.input", side_effect=answers):
            with contextlib.redirect_stdout(output):
                score = run_quiz()
        return score, output.getvalue()

    def test_correct_answers_give_full_score(self):
        answers = [question["answer"] for question in QUESTIONS]

        score, output = self.run_with_answers(answers)

        self.assertEqual(score, len(QUESTIONS))
        self.assertIn(f"You scored {len(QUESTIONS)} out of {len(QUESTIONS)}.", output)

    def test_invalid_and_lowercase_answers_are_handled(self):
        answers = ["not an option", QUESTIONS[0]["answer"].lower()]
        answers.extend(question["answer"] for question in QUESTIONS[1:])

        score, output = self.run_with_answers(answers)

        self.assertEqual(score, len(QUESTIONS))
        self.assertIn("Please enter A, B, C, D, or E.", output)

    def test_five_choice_question_accepts_answer_e(self):
        answers = ["E"]
        answers.extend(question["answer"] for question in QUESTIONS[1:])

        score, _ = self.run_with_answers(answers)

        self.assertEqual(score, len(QUESTIONS))

    def test_wrong_answer_shows_correct_choice(self):
        wrong_answer = next(
            letter for letter in QUESTIONS[0]["choices"]
            if letter != QUESTIONS[0]["answer"]
        )
        answers = [wrong_answer]
        answers.extend(question["answer"] for question in QUESTIONS[1:])

        score, output = self.run_with_answers(answers)

        correct_letter = QUESTIONS[0]["answer"]
        correct_choice = QUESTIONS[0]["choices"][correct_letter]
        self.assertEqual(score, len(QUESTIONS) - 1)
        self.assertIn(f"The correct answer is {correct_letter}. {correct_choice}.", output)


if __name__ == "__main__":
    unittest.main()
