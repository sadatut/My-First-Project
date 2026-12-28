"""A small multiple-choice quiz for practicing Python."""

import json
from pathlib import Path


with Path(__file__).with_name("questions.json").open(encoding="utf-8") as file:
    QUESTIONS = json.load(file)


def run_quiz():
    """Ask each question and return the number of correct answers."""
    score = 0
    print("Welcome to the Python Quiz!")
    print("Choose one of the listed letters for each question.\n")

    for number, question in enumerate(QUESTIONS, start=1):
        print(f"Question {number}: {question['question']}")
        for letter, choice in question["choices"].items():
            print(f"  {letter}. {choice}")
        answer_letters = list(question["choices"])
        valid_answers = ", ".join(answer_letters)
        if len(answer_letters) > 1:
            valid_answers = f"{', '.join(answer_letters[:-1])}, or {answer_letters[-1]}"

        while True:
            answer = input("Your answer: ").strip().upper()
            if answer in question["choices"]:
                break
            print(f"Please enter {valid_answers}.")

        if answer == question["answer"]:
            print("Correct!\n")
            score += 1
        else:
            correct_choice = question["choices"][question["answer"]]
            print(f"Not quite. The correct answer is {question['answer']}. {correct_choice}.\n")

    print(f"You scored {score} out of {len(QUESTIONS)}.")
    return score


if __name__ == "__main__":
    run_quiz()
