# Wizard101 Quiz Solver

Wizard101 Quiz Solver is a Python script that uses **LLM** (**Gemini**) API and DOM manipulation to automate obtaining paid currency in the game Wizard101.

## About

[Wizard101](https://www.wizard101.com/game) is an MMORPG game made by KingsIsle Entertainment, Inc. In the game there is a paid currency named Crowns, although creators of the game put a way to obtain them via solving trivia quizzes on their website.

When a trivia quiz is solved with at least 70% correct answers, it gives you 10 Crowns. You can only participate in 10 quizzes a day, so you can obtain maximum of 100 Crowns a day. 

This python script automates the process of collecting Crowns by launching a web driver (e.g. I used Microsoft Edge Web Driver) and manipulating DOM elements on the quiz. 

When an answer for a question is stored in folder *trivias*, program just selects it and proceeds. However, when the answer is unknown, it communicates with Gemini AI API, sending prompt and receiving an answer.

## How to install

1. Install Python 3.9+ and install packages: `pip install selenium requests time random`

2. Clone this repo: `git clone https://github.com/jakubwiszniewski1234/wizard101-quiz-solver`

3. Run the script in a terminal via `python quiz_solver.py`.

4. Pass login credentials to the terminal.