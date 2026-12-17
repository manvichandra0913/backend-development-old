-- Lecture 13: Introduction to Databases
-- Sample Student Management Database (PostgreSQL)

CREATE TABLE students (
    student_id SERIAL PRIMARY KEY,
    full_name VARCHAR(100) NOT NULL,
    branch VARCHAR(50) NOT NULL,
    email VARCHAR(120) UNIQUE NOT NULL,
    enrollment_date DATE NOT NULL
);

CREATE TABLE courses (
    course_id SERIAL PRIMARY KEY,
    course_name VARCHAR(100) NOT NULL
);

CREATE TABLE enrollments (
    enrollment_id SERIAL PRIMARY KEY,
    student_id INTEGER NOT NULL REFERENCES students(student_id),
    course_id INTEGER NOT NULL REFERENCES courses(course_id)
);

INSERT INTO students (full_name, branch, email, enrollment_date) VALUES
('Aarav Sharma', 'CSE', 'aarav@example.com', '2024-01-15'),
('Meera Singh', 'IT', 'meera@example.com', '2024-02-10'),
('Kabir Verma', 'CSE', 'kabir@example.com', '2024-03-05'),
('Ananya Rao', 'ECE', 'ananya@example.com', '2024-01-22'),
('Rohan Das', 'CSE', 'rohan@example.com', '2024-04-12');

INSERT INTO courses (course_name) VALUES
('Backend Development'),
('Database Systems'),
('Computer Networks');

INSERT INTO enrollments (student_id, course_id) VALUES
(1, 1), (1, 2), (2, 2), (3, 1), (4, 3), (5, 1);

-- View all students
SELECT * FROM students;

-- Filter students by branch
SELECT * FROM students WHERE branch = 'CSE';

-- Students enrolled after 1 February 2024
SELECT * FROM students WHERE enrollment_date > DATE '2024-02-01';

-- Update a student's branch
UPDATE students SET branch = 'CSE' WHERE student_id = 2;

-- Count students in each branch
SELECT branch, COUNT(*) AS student_count
FROM students
GROUP BY branch
ORDER BY branch;

-- Display student names with their enrolled courses
SELECT s.full_name, c.course_name
FROM enrollments e
JOIN students s ON e.student_id = s.student_id
JOIN courses c ON e.course_id = c.course_id
ORDER BY s.full_name, c.course_name;

-- Example delete (uncomment to practise):
-- DELETE FROM enrollments WHERE enrollment_id = 6;