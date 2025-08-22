# Task Service API

Simple FastAPI service for managing tasks with CRUD operations.

## Description

This service provides endpoints for:

- Creating tasks
- Listing all tasks
- Retrieving a task by ID
- Updating a task
- Deleting a task

The API uses **FastAPI**, **SQLAlchemy 2.x (async)**, and **Pydantic 2.x**.

---

## Quick Start with Docker

Make sure Docker and Docker Compose are installed.

Build and run the container:
==

docker-compose up --build

The API will be available at:

http://localhost:8000

API Documentation (Swagger UI)

You can access the interactive API documentation at:

http://localhost:8000/docs

Or the ReDoc documentation at:

http://localhost:8000/redoc

Running Tests
==

Tests are written with pytest and pytest-asyncio.

Run tests using the dedicated Docker Compose file:

docker compose -f docker-compose.test.yml up --build --abort-on-container-exit

This command will:

Build the test container

Run all tests

Stop all containers once tests finish