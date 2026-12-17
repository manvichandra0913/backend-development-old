# Lab Viva 2 — Containerizing a Node.js Application

## Aim
Package a small Node.js HTTP server into a Docker image and run it as a container.

## Requirements
- Docker Desktop

## Build and run
Run these commands from this directory:

```bash
docker build -t backend-demo .
docker run --rm -p 3000:3000 backend-demo
```

Open `http://localhost:3000`.

## Concepts
Dockerfile instructions, image creation, containers, port mapping, and reproducible environments.

## Verification
Build and run the image locally, then capture your own terminal and browser screenshots.