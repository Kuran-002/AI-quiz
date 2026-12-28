# Function to run a quiz given a list of questions
def run_quiz(questions):
    score = 0

    for q in questions:
        print(q["question"])
        print(q["options"])

        choice = int(input("Enter answer index (0-3): "))

        if choice == q["answer"]:
            print("Correct!")
            score += 1
        else:
            print("Incorrect!")

    print("Final score:", score, "/", len(questions))

    return score
