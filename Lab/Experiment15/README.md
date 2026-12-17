# Experiment 15 — Flask and SQLite Student Manager

## Aim
Create a small Flask application that stores student records in an SQLite database.

## Requirements
- Python 3.10+
- pip

## Setup and run
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```
Open `http://127.0.0.1:5000`.

## Features
- Add a student with a name and email.
- View all saved students.
- Store records in `students.db`, created automatically.

## Concepts
Flask routes, HTML forms, SQLite connections, parameterized SQL, and database persistence.

## Expected result
A browser page displays the student list and a form. Submitted records are saved in the local SQLite database.

## Verification
Add a sample record and refresh the page to confirm persistence. Capture your own screenshot after running the application.