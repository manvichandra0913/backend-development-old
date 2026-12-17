# Lab Viva 2 — Containerizing a Node.js Application

## Aim
Understand how a Node.js application can be packaged into a Docker image and run as a container.

## Requirements
- Docker Desktop
- Node.js is not required on the host when running the container.

## Build and run
From this directory:

```bash
docker build -t backend-demo .
docker run --rm -p 3000:3000 backend-demo
```

Open `http://localhost:3000`.

## Useful commands
```bash
docker image ls
docker ps
docker stop <container-id>
```

## Concepts
Dockerfile instructions, image creation, containers, port mapping, and reproducible environments.

## Verification
Build and run the image on your computer, then capture your own terminal and browser screenshots.