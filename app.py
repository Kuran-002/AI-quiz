
import json
from datetime import date

from quiz import run_quiz
from ai import generate_response
from database import init_db
from database import get_topics
from database import get_quizzes
from database import get_quiz
from database import get_topic_name
from database import get_history
from database import save_topic
from database import save_quiz
from database import save_result

previous_id = None

conn = init_db()

# Display the menu
print("1, Generate 5 practice questions")
print("2, Summarize the lecture notes")
print("3, View quiz history")
print("4, Redo a saved quiz")

while True:

    mode = input("Select mode: ")

    if mode == "1":
        instruction = """
        Generate 5 multiple-choice questions based on the student's lecture notes.
        Return only a valid JSON array in the following format:

        [
            {
                "question": "Example question",
                "options": ["A", "B", "C", "D"],
                "answer": 0
            }
        ]

        Each question must have 4 options.
        The answer must be the index of the correct option (0-3).
        Do not include Markdown or additional text.
        """

    elif mode == "2":
        instruction = "Summarize the lecture notes."

    # View quiz history
    elif mode == "3":
        history = get_history(conn)

        for row in history:
            print(row)

        continue

    # Redo a saved quiz
    elif mode == "4":
        saved_topic = get_topics(conn)

        for row in saved_topic:
            print(row)

        if not saved_topic:
            print("No saved topics found.")
            continue

        selected_topic = int(input("Select the topic ID: "))

        saved_quizzes = get_quizzes(conn, selected_topic)

        for row in saved_quizzes:
            print(row)

        if not saved_quizzes:
            print("No saved quizzes found for this topic.")
            continue

        selected_quiz = int(input("Select the quiz ID: "))

        quiz_row = get_quiz(conn, selected_quiz, selected_topic)

        if quiz_row is None:
            print("Quiz not found.")
            continue

        questions = json.loads(quiz_row[0])

        score = run_quiz(questions)

        topic_row = get_topic_name(conn, selected_topic)

        topic = topic_row[0]

        save_result(
            conn, topic, date.today().isoformat(),
            score, len(questions)
        )

        conn.commit()

        continue

    elif mode == "exit":
        break

    else:
        print("Invalid mode.")
        continue

    notes = input("Enter your lecture notes: ")

    if notes == "exit":
        break

    # Call the OpenAI API
    response = generate_response(notes, instruction, previous_id)

    if mode == "1":

        questions = json.loads(response.output_text)

        topic = input("Enter the topic: ")

        # Save the topic and retrieve its ID
        topic_id = save_topic(conn, topic, notes)

        # Save the generated quiz
        save_quiz(conn, topic_id, response.output_text)

        # Run the quiz
        score = run_quiz(questions)

        # Save the result
        save_result(
            conn, topic, date.today().isoformat(),
            score, len(questions)
        )

        conn.commit()


    elif mode == "2":
        print(response.output_text)

    # Maintain conversation context
    previous_id = response.id

# Close the database connection
conn.close()
