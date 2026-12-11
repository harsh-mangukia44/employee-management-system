# Employee Management System

A containerized three-tier Employee Management System built using Docker Compose, Flask, Gunicorn, MySQL, and Nginx.

## Architecture

```text
             User / Browser
                   |
                   v
             Nginx Frontend
                Port 8080
                   |
                   v
             Flask + Gunicorn
                Port 5000
                   |
                   v
                MySQL 8.0
                Port 3306
```

## Technologies Used

- Docker and Docker Compose
- Python and Flask
- Gunicorn (WSGI server)
- MySQL 8.0
- Nginx
- Linux / WSL2

## Project Structure

```text
employee-app/
├── backend/
│   ├── app.py
│   ├── Dockerfile
│   └── requirements.txt
├── database/
│   └── init.sql
├── frontend/
│   ├── index.html
│   └── nginx.conf
├── .backend.env.example
├── .db.env.example
├── .gitignore
├── compose.yaml
└── README.md
```

## Features

- Three-tier application architecture.
- Containerized frontend, backend, and database.
- Nginx reverse proxy for API requests.
- MySQL persistent storage.
- Docker Compose service orchestration.
- Database health checks and backend health checks.
- Gunicorn production WSGI server.
- Environment-based database configuration.

## Prerequisites

- Docker Engine
- Docker Compose plugin

## Setup and Installation

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd employee-app
```

### 2. Configure environment files

```bash
cp .db.env.example .db.env
cp .backend.env.example .backend.env
```

Update both files with your own database passwords.

Make sure `DB_PASSWORD` in `.backend.env` matches `MYSQL_PASSWORD` in `.db.env`.

### 3. Start the application

```bash
docker compose up -d --build
```

### 4. Check container status

```bash
docker compose ps
```

### 5. Access the application

Frontend:

http://localhost:8080

Employee API:

http://localhost:8080/api/employees

## Useful Docker Commands

```bash
# View running services
docker compose ps

# View logs
docker compose logs

# Follow backend logs
docker compose logs -f backend

# Stop services
docker compose stop

# Start services
docker compose start

# Stop and remove containers
docker compose down
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Backend status |
| GET | `/api/employees` | Retrieve all employees |

## Database

MySQL stores employee records in the `company` database.

The `database/init.sql` script creates the employees table and inserts sample records when MySQL initializes a fresh data directory.

## Learning Outcomes

This project demonstrates practical knowledge of:

- Dockerfile creation and image building.
- Container lifecycle management.
- Docker networking and service discovery.
- Docker volumes and persistent storage.
- Docker Compose orchestration.
- Nginx reverse proxy configuration.
- Gunicorn application serving.
- Docker health checks.
- Container logs and troubleshooting.
- Basic incident detection and recovery.

## Future Improvements

- Add employee creation, update, and deletion APIs.
- Implement authentication and authorization.
- Add input validation and error handling.
- Introduce automated testing.
- Add CI/CD using Jenkins or GitHub Actions.
- Add Prometheus and Grafana monitoring.

---

**Author:** Harsh
