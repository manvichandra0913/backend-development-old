# Experiment 5 — Express Routing and Middleware

## Aim
Build a small Express application that demonstrates routes, HTTP methods, route parameters, query parameters, and middleware.

## Requirements
- Node.js 18 or newer
- npm

## Run
```bash
npm install
npm start
```
Open `http://localhost:3000`.

## Routes
| Method | Route | Purpose |
|---|---|---|
| GET | / | Home message |
| GET | /about | About response |
| GET | /users/:id | Route parameter example |
| GET | /search?q=term | Query parameter example |
| POST | /echo | Return submitted JSON |

Test POST /echo with JSON body: `{"message":"Hello backend"}`.

## Concepts
- Express application and route handlers
- Middleware execution using `next()`
- URL parameters versus query strings
- JSON request and response handling

## Expected result
The routes return readable text or JSON. The POST endpoint returns the JSON object sent by the client.

## Verification
Run the commands locally and capture your own terminal/browser/API-client screenshots before submission.