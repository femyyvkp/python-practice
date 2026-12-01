import random
from datetime import date

questions = [
    {
        "question": "1. Who created Python?",
        "options": ["A. James Gosling", "B. Guido van Rossum",
                    "C. Dennis Ritchie", "D. Elon Musk"],
        "answer": "B"
    },
    {
        "question": "2. Which symbol is used for comments?",
        "options": ["A. //", "B. <!-- -->", "C. #", "D. **"],
        "answer": "C"
    },
    {
        "question": "3. Which function displays output?",
        "options": ["A. input()", "B. print()",
                    "C. display()", "D. show()"],
        "answer": "B"
    },
    {
        "question": "4. Which data type stores True or False?",
        "options": ["A. int", "B. str", "C. list", "D. bool"],
        "answer": "D"
    },
    {
        "question": "5. Which keyword creates a function?",
        "options": ["A. function", "B. def",
                    "C. create", "D. fun"],
        "answer": "B"
    }
]


def start_quiz():
    score = 0

    random.shuffle(questions)

    print("\n===== PYTHON QUIZ =====")
    print("Date:", date.today())
    print("Answer the following questions!")
    print("-------------------------")

    for question in questions:
        print("\n" + question["question"])

        for option in question["options"]:
            print(option)

        answer = input("Your answer (A/B/C/D): ").upper().strip()

        if answer == question["answer"]:
            print("Correct answer!")
            score += 1
        else:
            print("Wrong answer!")
            print("Correct answer:", question["answer"])

    print("\n===== QUIZ RESULT =====")
    print("Your score:", score, "/", len(questions))

    if score == 5:
        print("Excellent performance!")
    elif score >= 3:
        print("Good job!")
    else:
        print("Keep practising!")

    print("=======================")


while True:
    print("\n===== QUIZ MENU =====")
    print("1. Start Quiz")
    print("2. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        start_quiz()

    elif choice == "2":
        print("Thank you for playing!")
        break

    else:
        print("Invalid choice!")