# Dockerized Web Application

This project is a full-stack web application demonstrating a containerized setup using Docker and Docker Compose. It includes a PostgreSQL database, a Python FastAPI backend API, and a React frontend.

## Features

- **Backend API:** A Python API built with FastAPI for performing CRUD (Create, Read, Update, Delete) operations on "departments" and "names".
- **Frontend UI:** A simple, clean user interface built with React to display the data from the API.
- **Database:** A PostgreSQL database for persistent data storage.
- **Containerized:** All services are fully containerized with Docker, ensuring a consistent and reproducible environment.
- **Development Ready:** The setup includes live-reloading for both the backend and frontend, making development easy and efficient.

## Architecture

The application consists of three separate services defined in `docker-compose.yml`:

1.  **`db`:** A PostgreSQL 13 database service for storing application data. The data is persisted on the host machine via a Docker volume.
2.  **`api`:** The backend API built with Python and FastAPI. It provides endpoints to interact with the database.
3.  **`frontend`:** The user interface built with React. It fetches data from the `api` service and displays it to the user.

## Prerequisites

Before you begin, ensure you have the following installed on your system:

- [Docker](https://docs.docker.com/get-docker/)
- [Docker Compose](https://docs.docker.com/compose/install/)

## Getting Started

1.  **Clone the repository (or ensure you have the project files):**
    ```bash
    git clone <your-repository-url>
    cd <project-directory>
    ```

2.  **Build and Run the Application:**
    Use Docker Compose to build the images and start all the services.
    ```bash
    docker compose up --build
    ```
    This command will build the images for the `api` and `frontend` services and start all three containers.

3.  **Access the Services:**
    - **Frontend UI:** Open your web browser and navigate to `http://localhost:3000`
    - **Backend API Docs:** The API documentation (provided by Swagger UI) is available at `http://localhost:8000/docs`

## API Endpoints

The backend provides the following main endpoints:

- `GET /departments/`: Retrieve a list of all departments and their associated names.
- `POST /departments/`: Create a new department.
  - Body: `{ "name": "string" }`
- `GET /names/`: Retrieve a list of all names.
- `POST /names/`: Create a new name and associate it with a department.
  - Body: `{ "name": "string", "department_id": integer }`

## Running Tests

API tests can be run using `pytest`. The following command executes the test suite inside the running `api` container:

```bash
docker compose exec api pytest
```
