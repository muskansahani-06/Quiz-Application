quiz = {
    "What is the capital of India?": "Delhi",
    "Which language are you learning?": "Python",
    "How many days are there in a week?": "7",
    "What is 5 + 5?": "10"
}

def start_quiz():
    score = 0

    for question, answer in quiz.items():
        print("\n", question)
        user_answer = input("Enter your answer: ")

        if user_answer == answer:
            print("Correct Answer!")
            score += 1
        else:
            print("Wrong Answer!")
            print("Correct Answer:", answer)

    print("\nRESULT")
    print("Total Questions:", len(quiz))
    print("Correct Answers:", score)
    print("Wrong Answers:", len(quiz) - score)
    print("Final Score:", score, "/", len(quiz))

    percentage = (score / len(quiz)) * 100
    print("Percentage:", percentage, "%")

    if percentage >= 80:
        print("Grade: A")
    elif percentage >= 60:
        print("Grade: B")
    elif percentage >= 40:
        print("Grade: C")
    else:
        print("Grade: Fail")

start_quiz()