from pathlib import Path
import sqlite3
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

DB_PATH = Path(__file__).with_name("students.db")
app = FastAPI(title="Student Management API")


def connect():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def init_db():
    with connect() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                course TEXT NOT NULL
            )
        """)


class StudentInput(BaseModel):
    name: str = Field(min_length=1, max_length=80)
    email: str = Field(min_length=3, max_length=120)
    course: str = Field(min_length=1, max_length=80)


def as_dict(row):
    return dict(row)


@app.on_event("startup")
def startup():
    init_db()


@app.get("/")
def home():
    return {"message": "Student Management API", "docs": "/docs"}


@app.get("/students")
def list_students():
    with connect() as db:
        rows = db.execute("SELECT * FROM students ORDER BY id").fetchall()
    return [as_dict(row) for row in rows]


@app.get("/students/{student_id}")
def get_student(student_id: int):
    with connect() as db:
        row = db.execute("SELECT * FROM students WHERE id = ?", (student_id,)).fetchone()
    if row is None:
        raise HTTPException(status_code=404, detail="Student not found")
    return as_dict(row)


@app.post("/students", status_code=201)
def add_student(student: StudentInput):
    try:
        with connect() as db:
            cursor = db.execute(
                "INSERT INTO students (name, email, course) VALUES (?, ?, ?)",
                (student.name, student.email, student.course),
            )
            row = db.execute("SELECT * FROM students WHERE id = ?", (cursor.lastrowid,)).fetchone()
        return as_dict(row)
    except sqlite3.IntegrityError:
        raise HTTPException(status_code=409, detail="Email already exists")


@app.put("/students/{student_id}")
def update_student(student_id: int, student: StudentInput):
    with connect() as db:
        cursor = db.execute(
            "UPDATE students SET name = ?, email = ?, course = ? WHERE id = ?",
            (student.name, student.email, student.course, student_id),
        )
        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="Student not found")
        row = db.execute("SELECT * FROM students WHERE id = ?", (student_id,)).fetchone()
    return as_dict(row)


@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    with connect() as db:
        cursor = db.execute("DELETE FROM students WHERE id = ?", (student_id,))
    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Student not found")
    return {"message": "Student deleted"}
