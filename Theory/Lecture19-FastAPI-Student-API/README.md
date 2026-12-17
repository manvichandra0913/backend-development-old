# Lecture 19 – Student Management API

## Aim
Build a small REST API with FastAPI and SQLite to practise routes and CRUD operations.

## Requirements
Python 3.10 or newer.

## Setup
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
```

Open http://127.0.0.1:8000/docs to try the endpoints.

## Endpoints
- GET /students – list students
- GET /students/{student_id} – get one student
- POST /students – add a student
- PUT /students/{student_id} – update a student
- DELETE /students/{student_id} – remove a student

The database file is created automatically on first run. This is a learning example; run it locally and capture your own screenshots before submission.