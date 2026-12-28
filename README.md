# AI Study Assistant

An AI-powered study assistant that helps users learn any topic and track their progress.

## Features

- Generate multiple-choice quizzes using AI.
- Summarize lecture notes.
- Save topics and generated quizzes.
- Retake previously saved quizzes.
- Track quiz scores and study history.

## Technologies Used

- Python
- OpenAI API
- SQLite
- JSON
- Python-dotenv

## Project Structure

| File | Description |
|---|---|
| `app.py` | Main application and user interaction |
| `ai.py` | OpenAI API integration |
| `database.py` | Database management |
| `quiz.py` | Quiz execution and scoring |
| `.gitignore` | Excludes private and unnecessary files |

## Installation

1. Clone the repository:

   `git clone https://github.com/Kuran-002/AI-quiz.git`

2. Install the required libraries:

   `pip install openai python-dotenv`

3. Create a `.env` file and add your OpenAI API key:

   `OPENAI_API_KEY=your_api_key_here`

4. Run the application:

   `python app.py`

## Future Improvements

- Graphical user interface
- Improved error handling
- Performance visualization
- Personalized learning recommendations

## Project Status

The command-line version is functional. Further improvements and a graphical user interface are planned.

## Author

Khanh Bao Luong (Ken)

Computer Science student at UC San Diego.
