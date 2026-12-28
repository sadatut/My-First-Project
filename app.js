"use strict";

const welcomeSection = document.querySelector("#welcome");
const gameSection = document.querySelector("#game");
const resultSection = document.querySelector("#result");
const startButton = document.querySelector("#start-button");
const playAgainButton = document.querySelector("#play-again-button");
const answerForm = document.querySelector("#answer-form");
const choicesContainer = document.querySelector("#choices");
const questionHeading = document.querySelector("#question");
const progressText = document.querySelector("#progress");
const feedbackText = document.querySelector("#feedback");
const checkButton = document.querySelector("#check-button");
const nextButton = document.querySelector("#next-button");
const finalScore = document.querySelector("#final-score");
const loadError = document.querySelector("#load-error");

let questions = [];
let currentQuestion = 0;
let score = 0;
let answered = false;

async function loadQuestions() {
  try {
    const response = await fetch("questions.json");
    if (!response.ok) {
      throw new Error(`Could not load questions: ${response.status}`);
    }

    questions = await response.json();
    if (!Array.isArray(questions) || questions.length === 0) {
      throw new Error("The quiz has no questions.");
    }
    startButton.disabled = false;
  } catch (error) {
    console.error(error);
    loadError.hidden = false;
    startButton.disabled = true;
  }
}

function showQuestion() {
  const item = questions[currentQuestion];
  progressText.textContent = `Question ${currentQuestion + 1} of ${questions.length}`;
  questionHeading.textContent = item.question;
  feedbackText.textContent = "";
  choicesContainer.replaceChildren(choicesContainer.querySelector("legend"));
  answered = false;
  checkButton.hidden = false;
  checkButton.disabled = false;
  nextButton.hidden = true;

  for (const [letter, text] of Object.entries(item.choices)) {
    const label = document.createElement("label");
    label.className = "choice";

    const input = document.createElement("input");
    input.type = "radio";
    input.name = "answer";
    input.value = letter;

    const choiceText = document.createElement("span");
    choiceText.textContent = `${letter}. ${text}`;

    label.append(input, choiceText);
    choicesContainer.append(label);
  }
}

function beginQuiz() {
  currentQuestion = 0;
  score = 0;
  welcomeSection.hidden = true;
  resultSection.hidden = true;
  gameSection.hidden = false;
  showQuestion();
}

function checkAnswer(event) {
  event.preventDefault();
  if (answered) {
    return;
  }

  const selected = answerForm.querySelector('input[name="answer"]:checked');
  if (!selected) {
    feedbackText.textContent = "Choose an answer before checking.";
    return;
  }

  answered = true;
  const item = questions[currentQuestion];
  const correct = selected.value === item.answer;
  if (correct) {
    score += 1;
    feedbackText.textContent = "Correct!";
  } else {
    feedbackText.textContent = `Not quite. The answer is ${item.answer}. ${item.choices[item.answer]}.`;
  }

  for (const input of choicesContainer.querySelectorAll("input")) {
    input.disabled = true;
  }
  checkButton.hidden = true;
  nextButton.textContent = currentQuestion === questions.length - 1
    ? "See my score"
    : "Next question";
  nextButton.hidden = false;
  nextButton.focus();
}

function advanceQuiz() {
  currentQuestion += 1;
  if (currentQuestion < questions.length) {
    showQuestion();
    questionHeading.focus();
    return;
  }

  gameSection.hidden = true;
  resultSection.hidden = false;
  finalScore.textContent = `You scored ${score} out of ${questions.length}.`;
  playAgainButton.focus();
}

startButton.addEventListener("click", beginQuiz);
playAgainButton.addEventListener("click", beginQuiz);
answerForm.addEventListener("submit", checkAnswer);
nextButton.addEventListener("click", advanceQuiz);

loadQuestions();
