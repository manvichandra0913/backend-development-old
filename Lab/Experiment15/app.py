from flask import Flask, redirect, render_template_string, request, url_for
import sqlite3
from pathlib import Path

app = Flask(__name__)
DATABASE = Path(__file__).with_name("students.db")

PAGE = """
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Student Manager</title>
  <style>
    body{font-family:Arial,sans-serif;max-width:760px;margin:40px auto;padding:0 18px}
    form{display:grid;gap:10px;max-width:420px;margin:20px 0}
    input,button{padding:10px;font-size:1rem}
    table{border-collapse:collapse;width:100%;margin-top:20px}
    th,td{border:1px solid #ddd;padding:10px;text-align:left}
  </style>
</head>
<body>
  <h1>Student Manager</h1>
  <p>Flask application using SQLite for persistent storage.</p>
  <form method="post" action="{{ url_for('add_student') }}">
    <label>Name <input name="name" required maxlength="80"></label>
    <label>Email <input name="email" type="email" required maxlength="120"></label>
    <button type="submit">Add student</button>
  </form>
  <h2>Saved students</h2>
  {% if students %}
  <table>
    <thead><tr><th>ID</th><th>Name</th><th>Email</th></tr></thead>
    <tbody>
      {% for student in students %}
      <tr><td>{{ student[0] }}</td><td>{{ student[1] }}</td><td>{{ student[2] }}</td></tr>
      {% endfor %}
    </tbody>
  </table>
  {% else %}
  <p>No students have been added yet.</p>
  {% endif %}
</body>
</html>
"""

def get_connection():
    connection = sqlite3.connect(DATABASE)
    connection.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE
        )
    """)
    return connection

@app.get("/")
def index():
    with get_connection() as connection:
        students = connection.execute(
            "SELECT id, name, email FROM students ORDER BY id DESC"
        ).fetchall()
    return render_template_string(PAGE, students=students)

@app.post("/students")
def add_student():
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip().lower()
    if name and email:
        try:
            with get_connection() as connection:
                connection.execute(
                    "INSERT INTO students (name, email) VALUES (?, ?)",
                    (name, email)
                )
        except sqlite3.IntegrityError:
            return "That email address is already registered.", 409
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
