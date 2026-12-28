"""A small multiple-choice quiz for practicing Python."""


QUESTIONS = [
    {
        "question": "What is the capital of Somalia?",
        "choices": {
            "A": "Seoul",
            "B": "Tokyo",
            "C": "Beijing",
            "D": "Bangkok",
            "E": "Mogadishu"
        },
        "answer": "E",
    },
    {
        "question": "Which planet is the largest in our solar system?",
        "choices": {
            "A": "Earth",
            "B": "Mars",
            "C": "Jupiter",
            "D": "Venus",
        },
        "answer": "C",
    },
    {
        "question": "How many sides does a hexagon have?",
        "choices": {
            "A": "Five",
            "B": "Six",
            "C": "Seven",
            "D": "Eight",
        },
        "answer": "B",
    },
    {
        "question": "Which ocean is the largest?",
        "choices": {
            "A": "Atlantic Ocean",
            "B": "Indian Ocean",
            "C": "Arctic Ocean",
            "D": "Pacific Ocean",
        },
        "answer": "D",
    },
    {
        "question": "What are the three main branches of Pure Mathematics?" 
        ?",
        "choices": {
            "A": "Algebra, Analysis, and Geometry/Topology",
            "B": "String Theory,Calculus and Linear Algebra",
            "C": "Potential Theory,Mirror Symmetry,Stochastic Analysis",
            "D": "Mathematical Optimization, Operator Theory, Lattice Theory",
        },
        "answer": "A",
    },
]


def run_quiz():
    """Ask each question and return the number of correct answers."""
    score = 0
    print("Welcome to the Python Quiz!")
    print("Choose A, B, C, or D for each question.\n")

    for number, question in enumerate(QUESTIONS, start=1):
        print(f"Question {number}: {question['question']}")
        for letter, choice in question["choices"].items():
            print(f"  {letter}. {choice}")

        while True:
            answer = input("Your answer: ").strip().upper()
            if answer in question["choices"]:
                break
            print("Please enter A, B, C, or D.")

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
