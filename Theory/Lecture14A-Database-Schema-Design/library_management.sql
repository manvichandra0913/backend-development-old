-- Lecture 14A: Library Management Database (PostgreSQL)

CREATE TABLE authors (
    author_id SERIAL PRIMARY KEY,
    author_name VARCHAR(100) NOT NULL
);

CREATE TABLE books (
    book_id SERIAL PRIMARY KEY,
    title VARCHAR(150) NOT NULL,
    isbn VARCHAR(20) UNIQUE NOT NULL,
    publication_year INTEGER CHECK (publication_year >= 0)
);

CREATE TABLE book_authors (
    book_id INTEGER REFERENCES books(book_id) ON DELETE CASCADE,
    author_id INTEGER REFERENCES authors(author_id) ON DELETE CASCADE,
    PRIMARY KEY (book_id, author_id)
);

CREATE TABLE members (
    member_id SERIAL PRIMARY KEY,
    member_name VARCHAR(100) NOT NULL,
    email VARCHAR(120) UNIQUE NOT NULL
);

CREATE TABLE loans (
    loan_id SERIAL PRIMARY KEY,
    book_id INTEGER NOT NULL REFERENCES books(book_id),
    member_id INTEGER NOT NULL REFERENCES members(member_id),
    loan_date DATE NOT NULL,
    return_date DATE,
    CHECK (return_date IS NULL OR return_date >= loan_date)
);

INSERT INTO authors (author_name) VALUES
('R. K. Narayan'), ('Ruskin Bond'), ('Sudha Murty');

INSERT INTO books (title, isbn, publication_year) VALUES
('Malgudi Days', '978-1-00001', 1943),
('The Blue Umbrella', '978-1-00002', 1980),
('Wise and Otherwise', '978-1-00003', 2002);

INSERT INTO book_authors (book_id, author_id) VALUES
(1, 1), (2, 2), (3, 3);

INSERT INTO members (member_name, email) VALUES
('Isha Kapoor', 'isha@example.com'),
('Dev Malhotra', 'dev@example.com');

INSERT INTO loans (book_id, member_id, loan_date, return_date) VALUES
(1, 1, '2025-01-10', '2025-01-20'),
(2, 2, '2025-01-12', NULL);

-- Books with their authors
SELECT b.title, a.author_name
FROM book_authors ba
JOIN books b ON ba.book_id = b.book_id
JOIN authors a ON ba.author_id = a.author_id;

-- Current and previous loans with member names
SELECT m.member_name, b.title, l.loan_date, l.return_date
FROM loans l
JOIN members m ON l.member_id = m.member_id
JOIN books b ON l.book_id = b.book_id
ORDER BY l.loan_date;

-- Count books currently on loan
SELECT COUNT(*) AS active_loans
FROM loans
WHERE return_date IS NULL;