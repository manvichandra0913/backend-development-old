# Backend Development Coursework

A structured collection of practical exercises, lecture demonstrations, and assignments related to backend web development. Practical folder names follow the experiment naming style used in the reference repository where applicable.

## Repository structure

```text
.
├── Lab/
│   ├── Experiment1/
│   ├── experiment5/
│   ├── experiment7_8/
│   ├── Lab_12/
│   ├── Lab_13/
│   ├── Experiment13B/
│   ├── Experiment15/
│   └── Labviva2/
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

Install the tools required by the selected practical:
- Node.js 18+ and npm for JavaScript projects
- Python 3.10+ and pip for Flask/FastAPI projects
- Docker Desktop for the Docker practical
- Visual Studio Code or another code editor

### Node.js
Open the relevant practical folder and run:

```bash
npm install
npm start
```

Check the folder-level README if its start command differs.

### Python
Create and activate a virtual environment, install dependencies, and run the entry point specified in that practical's README:

```bash
python -m venv .venv
pip install -r requirements.txt
python app.py
```

### Docker practical
From `Lab/Labviva2`:

```bash
docker build -t backend-demo .
docker run --rm -p 3000:3000 backend-demo
```

## Documentation and verification

See [Coursework Index](docs/COURSEWORK-INDEX.md) for the practical and theory folder list. Run each project locally and add genuine screenshots and observations after verifying it.

## Status and academic integrity

The added examples are independently prepared learning implementations based on common backend-development topics. Folder coverage does not guarantee that every item matches the instructor's official experiment list. Confirm exact requirements and numbering with the instructor. No practical is described as locally verified until it has actually been run.

## Repository hygiene

- Never commit real passwords, API keys, or private `.env` files.
- Use `.env.example` for placeholder configuration.
- Keep dependencies, virtual environments, and cache files out of version control.
