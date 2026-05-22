# Wizard101 Quiz Solver

Wizard101 Quiz Solver is a Python script that uses an LLM (Gemini API) and DOM manipulation to automate earning paid currency in the game Wizard101.

## About

[Wizard101](https://www.wizard101.com/game) is an MMORPG developed by KingsIsle Entertainment, Inc. The game features a paid currency called Crowns; however, the developers provide a way to earn them by solving trivia quizzes on their website.

If you score at least 70% correct answers in a quiz, you receive 10 Crowns. You can complete up to 10 quizzes per day, allowing you to earn a maximum of 100 Crowns daily.

This Python script automates the process of collecting Crowns by launching a web driver (e.g., [Microsoft Edge WebDriver](https://developer.microsoft.com/en-us/microsoft-edge/tools/webdriver/)) and interacting with DOM elements on the quiz pages.

If an answer to a question is already stored in the *trivias* folder, the program selects it automatically. Otherwise, it queries the Gemini API by sending a prompt and receiving an answer.

## How to install

1. Install Python 3.9+ and the required packages:
   `pip install selenium requests`

2. Download [Microsoft Edge WebDriver](https://developer.microsoft.com/en-us/microsoft-edge/tools/webdriver/) (the version in the repository may be outdated). If you want to use a different web driver, modify the script accordingly.

3. Clone the repository:
   `git clone https://github.com/jakubwiszniewski1234/wizard101-quiz-solver`

4. Run the script:
   `python quiz_solver.py`

5. Enter your login credentials in the terminal.