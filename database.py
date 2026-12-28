
import sqlite3


def init_db():
    conn = sqlite3.connect("study.db")

    conn.execute("PRAGMA foreign_keys = ON")

    # Create the results table
    conn.execute("""
        CREATE TABLE IF NOT EXISTS results (
            id INTEGER PRIMARY KEY,
            date TEXT,
            topic TEXT,
            score INTEGER,
            total INTEGER
        )
    """)

    # Create the topics table
    conn.execute("""
        CREATE TABLE IF NOT EXISTS topics (
            id INTEGER PRIMARY KEY,
            name TEXT UNIQUE NOT NULL,
            notes TEXT NOT NULL
        )
    """)

    # Create the quizzes table
    conn.execute("""
        CREATE TABLE IF NOT EXISTS quizzes (
            id INTEGER PRIMARY KEY,
            topic_id INTEGER NOT NULL,
            question TEXT NOT NULL,
            FOREIGN KEY (topic_id) REFERENCES topics(id)
        )
    """)

    conn.commit()

    return conn


# Retrieve all saved topics
def get_topics(conn):
    return conn.execute(
        "SELECT id, name FROM topics"
    ).fetchall()


# Retrieve all quiz IDs for a topic
def get_quizzes(conn, topic_id):
    return conn.execute(
        "SELECT id FROM quizzes WHERE topic_id = ?",
        (topic_id,)
    ).fetchall()


# Retrieve a specific quiz
def get_quiz(conn, quiz_id, topic_id):
    return conn.execute(
        "SELECT question FROM quizzes WHERE id = ? AND topic_id = ?",
        (quiz_id, topic_id)
    ).fetchone()


# Retrieve the topic name
def get_topic_name(conn, topic_id):
    return conn.execute(
        "SELECT name FROM topics WHERE id = ?",
        (topic_id,)
    ).fetchone()


# Retrieve quiz history
def get_history(conn):
    return conn.execute(
        "SELECT * FROM results"
    ).fetchall()


# Save a topic and return its ID
def save_topic(conn, topic, notes):
    conn.execute(
        "INSERT OR IGNORE INTO topics (name, notes) VALUES (?, ?)",
        (topic, notes)
    )

    result = conn.execute(
        "SELECT id FROM topics WHERE name = ?",
        (topic,)
    ).fetchone()

    return result[0]


# Save a generated quiz
def save_quiz(conn, topic_id, questions_json):
    conn.execute(
        "INSERT INTO quizzes (topic_id, question) VALUES (?, ?)",
        (topic_id, questions_json)
    )


# Save a quiz result
def save_result(conn, topic, date, score, total):
    conn.execute(
        "INSERT INTO results (topic, date, score, total) VALUES (?, ?, ?, ?)",
        (topic, date, score, total)
    )
