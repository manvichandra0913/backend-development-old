# Experiment 13B — REST API with CRUD Operations

## Aim
Create a REST API for managing tasks using Express and a JSON file for simple persistence.

## Requirements
- Node.js 18 or newer
- npm

## Run
```bash
npm install
npm start
```
The API runs at `http://localhost:3000`.

## Endpoints
| Method | Endpoint | Action |
|---|---|---|
| GET | /api/tasks | List all tasks |
| GET | /api/tasks/:id | Read one task |
| POST | /api/tasks | Create a task |
| PUT | /api/tasks/:id | Update a task |
| DELETE | /api/tasks/:id | Delete a task |

Example POST body:
```json
{"title":"Complete backend practical","completed":false}
```

## Concepts
REST conventions, HTTP status codes, JSON request bodies, CRUD operations, and basic file-based persistence.

## Note
This JSON-file store is intended for a local learning exercise, not concurrent production traffic. Do not store passwords or sensitive data in it.

## Verification
Test each endpoint with an API client or curl and capture your own screenshots after running the server.