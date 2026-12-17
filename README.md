# Backend Development Coursework

A structured collection of practical exercises, lecture demonstrations, and assignments related to backend web development. The repository includes JavaScript/Node.js, Express, Python web frameworks, browser storage, databases, REST APIs, and containerization.

## Repository structure

```text
.
├── Lab/
│   ├── Exp_1/
│   ├── experiment5/
│   ├── experiment7_8/
│   ├── Lab_12/
│   ├── Lab_13/
│   ├── Experiment13B/
│   ├── Experiment15/
│   └── LabViva2/
├── Theory/
│   ├── Assignment-1-Notes-Manager/
│   ├── L01-Node.js-Basics/
│   ├── L04-HTTP-Requests-and-Responses/
│   ├── L05-RESTful-APIs-FastAPI/
│   ├── L06-Session-Control/
│   └── L07-Web-Storage/
└── docs/
    └── COURSEWORK-INDEX.md
```

## Topics covered

- Node.js servers and Express routing
- HTTP methods, middleware, URL parameters, and JSON
- EJS templating and HTML responses
- Flask and FastAPI fundamentals
- REST API design and CRUD operations
- Cookies, sessions, localStorage, and sessionStorage
- SQLite database connectivity
- Authentication application structure
- Docker images and containers

## Getting started

### Requirements
Install the tools needed by the exercise you want to run:
- Node.js 18+ and npm for JavaScript projects
- Python 3.10+ and pip for Flask/FastAPI projects
- Docker Desktop for the Docker practical
- Visual Studio Code or another code editor

### Node.js project
Open the selected folder in a terminal and run:

```bash
npm install
npm start
```

If the folder does not define a start script, follow its README or run the specified entry-point file with Node.js.

### Python project
Create and activate a virtual environment, then install the folder's requirements:

```bash
python -m venv .venv
pip install -r requirements.txt
python app.py
```

The exact start command may differ by project; use the folder-level README.

### Docker practical
From `Lab/LabViva2`:

```bash
docker build -t backend-demo .
docker run --rm -p 3000:3000 backend-demo
```

## Documentation and verification

The [coursework index](docs/COURSEWORK-INDEX.md) links to the individual practicals. Read each folder's README before running it. Run and verify each project locally, then add your own genuine screenshots and observations.

## Academic integrity and status

This repository uses common backend-development topics as a study and coursework reference. The added examples are independently written learning implementations. Folder coverage does not guarantee that every item matches the instructor's official experiment list. Confirm required experiment numbering and submission criteria with the course instructor.

## Repository hygiene

- Never commit real passwords, API keys, or private `.env` files.
- Use `.env.example` for placeholder configuration.
- Keep dependencies, virtual environments, and cache files out of version control.
