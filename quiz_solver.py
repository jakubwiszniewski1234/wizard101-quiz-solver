from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import selenium.common.exceptions

from time import sleep
from random import sample, choice

import requests

# --- GLOBAL SETTINGS ---
# Folder with trivia question and answer files
trivia_folder = "trivias"

# Request to AI handler
request_url = "https://flask-request-handler.onrender.com" 

def promptify(quiz, question, options):
    """Constructs prompt ready to be sent to and interpreted by Gemini AI."""
    prompt = f"""
    Pick the correct answer from the following options. Write only the number of answer without any additional explanation. Your answer should be one of the following digits: "0", "1", "2", "3". Answer should contain only one digit with no punctuation or spaces. If you are not sure about the answer, pick the most probable one or choose randomly.
    ---
    Quiz: {quiz}
    Question: {question}
    Options: {', '.join(f"{i}. {options[i]}" for i in range(4))}
    ---
    Format of the answer: "<digit>". For example: "2".
    """
    return prompt

def response(quiz, question, options, attempts = 3):
    """Get a response from AI."""
    prompt = promptify(quiz, question, options)
    # print(prompt)
    payload = {"prompt": prompt, "max_tokens": 10, "temperature": 0}
    headers = {"Content-Type": "application/json"}
    AI_response = requests.post(f"{request_url}/api/gemini", json=payload, headers=headers)
    if AI_response.ok:
        result = AI_response.json()
        answer = result.get("response", "").strip()
        print(f"AI response: {answer}")
        return answer
    else:
        print(f"Error from AI service: {AI_response.status_code} - {AI_response.text}")
        print("Waiting for AI to recover...")
        sleep(30)
        if attempts <= 0:
            print("No attempts left, returning random answer.")
            return None
        print("Trying again...")
        return response(quiz, question, options, attempts - 1)

# Wake up the AI service
print("Waking up AI service...")
wake_up = requests.get(f"{request_url}/health", timeout=60)
print("AI service woke up!")

def set_visible(element):
    """Changes element's visibility tag to 'visible'."""
    driver.execute_script("""arguments[0].style.visibility = 'visible';""", element)

# Get user login details
username = input("Enter your username: ")
password = input("Enter your password: ")

# Paths to Edge driver and binary
edge_driver_path = r"C:\Users\oem\Desktop\rozwiazywacz_quizow_python\msedgedriver.exe"
edge_binary_path = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

# WebDriver options
edge_options = Options()
edge_options.binary_location = edge_binary_path
edge_options.add_argument("--inprivate")

# --- MAIN PROGRAM ---
# -- SETUP --
# Launch Edge browser
service = Service(edge_driver_path)
driver = webdriver.Edge(service=service, options=edge_options)
driver.set_window_position(-10000, 0)
driver.set_window_size(1300, 1080)

# Open the target website
driver.get("https://www.wizard101.com/game")

# Wait for a button to appear and click it
try:
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.ID, "onetrust-reject-all-handler"))
    ).click()
    print("Clicked 'reject all' button.")
except Exception as e:
    pass

# Complete login form
try:
    username_input = driver.find_element(By.ID, "loginUserName")
    password_input = driver.find_element(By.ID, "loginPassword")
    
    username_input.send_keys(username)
    password_input.send_keys(password)

    password_input.send_keys(Keys.RETURN)  # Press Enter to submit
except Exception as e:
    pass

sleep(1)  # Wait for login to complete

# -- QUIZ --
# Pick 10 trivia samples from trivia list
quizes = ["advanced-spelling-trivia", "book-quotes-trivia", "famous-poets", "spelling-trivia", "norse-mythology-trivia", "constellations-trivia", "big-cats-trivia", "farm-facts-trivia", "chemical-elements-trivia", "heart-trivia", "apollo-missions-trivia", "ancient-egypt-trivia", "early-american-history-trivia"]

quizes_sample = sample(quizes, len(quizes))

next_question = None

def load_questions(quiz):
    """Loads saved questions from the disk."""
    questions = list()
    with open(f"./{trivia_folder}/{quiz}.txt", "a+") as question_file:
        question_file.seek(0)
        questions_answers = question_file.readlines()
        for question_answer in questions_answers:
            question_text, answer_text = question_answer.strip().split("::")
            questions.append((question_text, answer_text))
    print(f"Loaded {len(questions)} questions from database.")
    return questions

# Go through each quiz URL
for quiz in quizes_sample:
    print(f"Starting quiz: {quiz}")
    driver.get(f"https://www.wizard101.com/quiz/trivia/game/{quiz}")
    question_number = 0
    sleep(.5)
    # Try to find if the quiz is already completed
    try:
        # Find the element that indicates the quiz is done and skip that quiz
        question_done = driver.find_element(By.CLASS_NAME, "quizThrottle")
        print("Quiz already completed, skipping...")
        continue
    except selenium.common.exceptions.NoSuchElementException:
        # Proceeding with the quiz
        pass

    # Load questions from database
    questions = load_questions(quiz)

    # Loop through all questions
    while True:
        try:
            # Get question text
            try:
                question = WebDriverWait(driver, 10).until(
                    EC.visibility_of_element_located((By.CLASS_NAME, "quizQuestion"))
                )
            except Exception as e:
                print(f"Error finding question text element on question {question_number} of quiz {quiz}.")

            # Get answer divs, answer radio buttons and respective answers texts
            try:
                answer_divs = driver.find_elements(By.CLASS_NAME, "answer")
                #print(f"Found {len(answer_divs)} answer divs.")
            except Exception as e:
                print(f"Error finding answer divs on question {question_number} of quiz {quiz}.")
                continue

            try:
                for answer_div in answer_divs:
                    set_visible(answer_div)
                #print("Made all answer divs visible.")
            except Exception as e:
                print(f"Error making answer divs visible on question {question_number} of quiz {quiz}.")
                continue

            answer_texts = [answer.text for answer in answer_divs]

            try:
                radio_buttons = []
                for answer_div in answer_divs:
                    radio_button = answer_div.find_element(By.CLASS_NAME, "answerBox")
                    radio_buttons.append(radio_button)
                print(f"Found {len(radio_buttons)} radio buttons.")
            except Exception as e:
                print(f"Error finding radio_buttons on question {question_number} of quiz {quiz}.")

            # Show question
            print(f"---------------------------------\n{question.text}")
            print(answer_texts)

            next_question_button = driver.find_element(By.CLASS_NAME, "buttonDiv")
            try:
                set_visible(next_question_button.find_element(By.ID, "nextQuestion"))
            except Exception as e:
                pass

            # Find possible answers in database
            print("Trying to find answer in database...")
            picked_answer = None
            save_question = True
            possible_answers = []
            for q in questions:
                if q[0] in question.text:
                    print(f"Found a possible answer: {q[1]}")
                    possible_answers.append(q[1])

            # Check possible answers from database
            if not possible_answers:
                print("No answer found in database.")

            if possible_answers:
                print(f"Possible answers from database: {possible_answers}")

            for pa in possible_answers:
                if pa in answer_texts:
                    picked_answer = answer_texts.index(pa)
                    print(f"Found matching answer in database: {pa} (no. {picked_answer})")
                    save_question = False
                    break
            
            # If couldn't find answer in database, ask AI
            if picked_answer is None:
                answer = response(quiz, question.text, answer_texts)
                if answer is None:
                    answer_index = choice(range(4))
                    save_question = False
                else:
                    if len(answer) == 1 and answer in "0123":
                        answer_index = int(answer)
                    else:
                        answer_index = choice(range(4))
                        save_question = False
                    
                if 0 <= answer_index < len(radio_buttons):
                    picked_answer = answer_index
                else:
                    picked_answer = choice(range(4))

                sleep(5)
            
            

            # Get next question button
            next_question = next_question_button.find_element(By.ID, "nextQuestion")

            # Save question to file
            if save_question:
                with open(f"{trivia_folder}/{quiz}.txt", "a", encoding="utf-8") as question_file:
                    question_file.write(f"{question.text}::{answer_texts[picked_answer]}\n")
                print("Question saved to file.")

            # Select the answer and go to the next question
            radio_buttons[picked_answer].click()
            print("Radio button clicked.")
            if "Get" in next_question.text:
                break
            sleep(.3)
            next_question.click()

        except Exception as e:
            print(f"Error on question {question_number + 1} of quiz {quiz}: {e}")
            break

    next_question.click() # Click to finish the quiz

    sleep(.5)
    # First claim the reward button
    try:
        first_link = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CLASS_NAME, "kiaccountsbuttongreen"))
        )
        first_link.click()
    except Exception as e:
        print(f"Error clicking first button after quiz {quiz}: {e}")
        continue
    
    #driver.set_window_position(300, 0)
    sleep(1.5) # Wait for the next button to appear
    driver.switch_to.frame("jPopFrame_content")
    sleep(.3)
    try:
        second_link = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(
                (By.ID, "submit")
            )
        )

    # Second claim the reward button
    except Exception as e:
        print(f"Error finding second button after quiz {quiz}: {e}")
        continue
    second_link.click()

    iframes = driver.find_elements(By.TAG_NAME, "iframe")
    for iframe in iframes:
        if "captcha" in iframe.get_attribute("src"):
            driver.switch_to.frame(iframe)
            print("Captcha detected! Please solve it manually.")
            driver.switch_to.default_content()
            driver.set_window_position(300, 0)
            while True:
                reward = driver.find_element(By.CLASS_NAME, "quizMedallion")
                if "%" in reward.text:
                    print(reward.text)
                    break
                else:
                    sleep(.5)
                    continue
            print(f"Captcha done!")
            driver.set_window_position(-10000, 0)
            break

    # Wait before moving to the next quiz
    sleep(1) 

print("Program finished!")
driver.quit()