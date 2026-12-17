# Backend Development Portfolio

A hands-on collection of backend development labs, lecture exercises, and assignments. This repository is maintained as a learning portfolio: each topic is organized with source code and, where useful, setup notes and explanations.

## Repository structure

```text
.
├── Lab/
│   ├── Exp_1/
│   ├── Lab_12/
│   │   ├── Part_A/
│   │   ├── Part_B/
│   │   └── Report.md
│   └── Lab_13/
│       └── Part_A/
├── Theory/
│   ├── Assignment-1-Notes-Manager/
│   ├── L01-Node.js-Basics/
│   ├── L04-HTTP-Requests-and-Responses/
│   ├── L05-RESTful-APIs-FastAPI/
│   ├── L06-Session-Control/
│   └── L07-Web-Storage/
└── README.md
```

## Topics covered

### Node.js and Express
- Creating a basic Node.js server
- Defining multiple routes
- Working with JSON data
- Returning HTML responses
- Rendering dynamic pages with EJS
- Handling form and user-related routes

### Python backend development
- Flask application basics
- Routes and JSON request/response handling
- FastAPI fundamentals and REST-style endpoints

### Web application concepts
- HTTP requests and responses
- Query strings
- Cookies and sessions
- JSON, local storage, and session storage
- Authentication flow, routes, middleware, and database connection patterns

## Getting started

### Requirements
Install the tools required by the specific exercise:
- Node.js and npm for JavaScript projects
- Python 3 for Flask/FastAPI exercises
- A code editor such as Visual Studio Code

### Run a Node.js exercise

1. Open the required exercise folder in the terminal.
2. Install its dependencies if a `package.json` is present:

   ```bash
   npm install
   ```

3. Run the command specified in that folder's `package.json`. For a simple server file, this may be:

   ```bash
   node server.js
   ```

4. Open the local URL printed in the terminal.

### Run a Python exercise

1. Open the exercise folder.
2. Install the dependencies listed in its `requirements.txt`, if provided:

   ```bash
   pip install -r requirements.txt
   ```

3. Start the application using the framework's development command or the instructions in that exercise.

> Each folder may have its own dependencies and run command. Check its README or package configuration before running it.

## Learning approach

The repository is organized around small, focused exercises. The goal is to understand what each program does, run it locally, make changes, and document the outcome. Code and explanations will be improved as the coursework progresses.

## Notes

- Do not commit real passwords, API keys, database credentials, or private environment files.
- Use the provided `.env.example` as a template where applicable.
- Generated dependencies such as `node_modules`, virtual environments, and cache files should remain out of version control.
