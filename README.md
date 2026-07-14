# Distributed Task Queue System

A containerized backend system for submitting, processing, retrying, and tracking asynchronous jobs with FastAPI, Celery, Redis, and PostgreSQL.

> **Original project year:** 2026  
> **Public repository reconstruction:** July 2026  
> **Status:** Active portfolio reconstruction using verified, original work only

## Current Public Implementation

This repository currently includes:

- FastAPI job-submission API
- Celery background workers
- Redis message broker
- PostgreSQL job-state persistence
- Retry handling with exponential backoff
- Job status tracking
- Structured job results
- Docker Compose development environment
- Automated API and service tests
- GitHub Actions continuous integration

## Architecture

```text
Client
  ↓
FastAPI API
  ↓
PostgreSQL job record
  ↓
Redis queue
  ↓
Celery worker
  ↓
Job result / failure state
  ↓
PostgreSQL status update
```

## Supported Job Types

The public reconstruction includes a sample data-processing task that:

1. Accepts a list of numbers
2. Calculates count, sum, average, minimum, and maximum
3. Persists job status and results
4. Retries simulated transient failures

## API Endpoints

### Health check

```http
GET /health
```

### Submit a job

```http
POST /jobs
Content-Type: application/json
```

Example:

```json
{
  "values": [10, 20, 30, 40],
  "simulate_failure": false
}
```

### Get job status

```http
GET /jobs/{job_id}
```

## Run with Docker

```bash
docker compose up --build
```

The API will be available at:

```text
http://localhost:8000/docs
```

## Run Tests

```bash
pip install -r requirements.txt
pytest
```

## Project Structure

```text
distributed-task-queue/
├── app/
│   ├── __init__.py
│   ├── celery_app.py
│   ├── database.py
│   ├── main.py
│   ├── models.py
│   ├── schemas.py
│   ├── service.py
│   └── tasks.py
├── tests/
│   ├── test_api.py
│   └── test_service.py
├── .github/
│   └── workflows/
│       └── ci.yml
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── pyproject.toml
├── .env.example
└── .gitignore
```

## Development Timeline

- **2026:** Original project work
- **July 2026:** Public portfolio reconstruction and documentation

The résumé does not state exact original months, so this repository does not claim a more specific development period.

## Accuracy Note

This repository distinguishes between the current public implementation and any broader features described elsewhere. Do not upload proprietary code, private data, credentials, or material you do not own.
