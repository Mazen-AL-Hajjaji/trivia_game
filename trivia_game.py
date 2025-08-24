# What we need
# list of questions
# store the answers
# randomly pick a question
# ask the question
#see if they are correct
#keep track of the score
#tll the user their score

#pick a random question
import random

# list of the questions and storing the answers
questions = {
    "What is the keyword to define a function in Python?": "def",
    "What data type is used to store text in Python?": "str",
    "What symbol is used to comment a single line in Python?": "#",
    "What is the output of 3 + 2 * 2 in Python?": "7",
    "Which built-in function is used to get the length of a list in Python?": "len",
    "What keyword is used to create a class in Python?": "class",
    "What is the correct file extension for Python files?": ".py",
    "Which operator is used for exponentiation in Python?": "**",
    "What is the method to add an item to the end of a list in Python?": "append",
    "What is the keyword to handle exceptions in Python?": "try",
    "What is the output of the expression 10 // 3 in Python?": "3",
    "Which keyword is used to import a module in Python?": "import",
}

def python_trivia_game():
    questions_list = list(questions.keys())
    total_questions = 8
    score = 0

    selected_questions = random.sample(questions_list, total_questions)
    
    for idx, question in enumerate(selected_questions):
        print(f"Q{idx + 1}. {question}")
        user_answer = input("Your answer: ").lower().strip()
        correct_answer = questions[question]
        if user_answer == correct_answer.lower():
            print("Correct!\n")
            score += 1
        else:
            print(f"Wrong. The correct answer is: {correct_answer}\n")

    print(f"Game over! Your final score is {score} ot of {total_questions}\n")

python_trivia_game()