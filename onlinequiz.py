import time

print("******************")
print("Welcome to my Quiz Game!!!")

score = 0
time_limit = 10  # seconds per question

question_bank = [
    {"text":"The ability of one class to acquire methods and attributes of another class is called.","answer":"A"},
    {"text":"Which of the following is the type of inheritance?","answer":"D"},
    {"text":"What type of inheritance has multiple subclasses to a single superclass?","answer":"C"},
    {"text":"What is the depth of multilevel inheritance in python?","answer":"C"},
    {"text":"What does MRO stand for?","answer":"B"}
]

options = [
    ["A. Inheritance","B. Abstraction","C. Polymorphism","D. Objects"],
    ["A. Single","B. Double","C. Multiple","D. Both A & C"],
    ["A. Multiple Inheritance","B. Multilevel Inheritance","C. Hierarchical Inheritance","D. None of these"],
    ["A. Two level","B. Three level","C. Any level","D. None of these"],
    ["A. Method Recursive Object","B. Method Resolution Order","C. Main Resolution Order","D. Method Resolution Object"]
]

def check_answer(user_guess, correct_answer):
    return user_guess == correct_answer

for question_num in range(len(question_bank)):
    print("******************************")
    print(question_bank[question_num]["text"])

    for i in options[question_num]:
        print(i)

    print(f"You have {time_limit} seconds to answer...")

    start_time = time.time()
    guess = input("Enter your answer (A/B/C/D): ").upper()
    end_time = time.time()

    time_taken = end_time - start_time

    if time_taken > time_limit:
        print("Time's up!")
        print(f"The correct answer is {question_bank[question_num]['answer']}")
    else:
        if check_answer(guess, question_bank[question_num]["answer"]):
            print("Correct answer")
            score += 1
        else:
            print("Incorrect answer")
            print(f"The correct answer is {question_bank[question_num]['answer']}")

    print(f"Your current score is {score}/{question_num+1}")

print("******************************")
print(f"You have given {score} correct answers")
print(f"Your final score is {(score/len(question_bank))*100}%")