# Backend Take-Home Challenge Template

A reusable backend foundation built with Python and FastAPI, designed to accelerate the setup phase of take-home challenges. Instead of spending time configuring infrastructure and architecture from scratch, this template provides a working starting point that can be adapted to the specific requirements of each challenge.

The current implementation includes a complete CRUD API for an `Item` resource as a working example. This example is intentionally generic and is meant to be replaced or extended when applying the template to a real challenge.

---

## Badges
[![CircleCI](https://dl.circleci.com/status-badge/img/gh/andresisfx/Take-home-challenge/tree/main.svg?style=svg)](https://dl.circleci.com/status-badge/redirect/gh/andresisfx/Take-home-challenge/tree/main)

---

## Features

- REST API built with FastAPI
- Full CRUD for the `Item` resource:
  - `GET /items` — list all items
  - `GET /items/{id}` — retrieve a single item by ID
  - `POST /items` — create a new item
  - `PUT /items/{id}` — update an existing item
  - `DELETE /items/{id}` — delete an item
- Input validation using Pydantic schemas
- Business rule enforcement in the domain layer (e.g. price cannot be negative)
- PostgreSQL database with SQLAlchemy ORM
- Database migrations managed with Alembic
- Clean Architecture with separated Domain, Application, Infrastructure, and Presentation layers
- Dependency injection via FastAPI `Depends`
- Automated test suite with Pytest
- Fully containerized with Docker and Docker Compose
- Interactive API documentation via Swagger UI

---

## Prerequisites

- [Docker](https://www.docker.com/) installed and running
- [Docker Compose](https://docs.docker.com/compose/) available (included with Docker Desktop)
- [Git](https://git-scm.com/)

No local Python installation is required to run the application — everything runs inside Docker. A local Python environment is only needed if you want to run the tests directly on your machine.

---

## How to Run the API

### 1. Clone the repository

```bash
git clone <repository-url>
cd takehome-challenge-template
```

### 2. Configure environment variables

```bash
cp .env.example .env
```

Open `.env` and set the values appropriate for your environment. See the [Environment Variables](#environment-variables) section for details.

### 3. Start the application

```bash
./scripts/start.sh
```

This builds the application image, starts both the FastAPI app and the PostgreSQL database, and runs all pending database migrations.

### 4. Verify the application is running

Open your browser at:

```
http://localhost:8001/docs
```

> **Note:** The application is mapped to port `8001` on the host to avoid conflicts with other local services. See `docker-compose.yml` to change this.

### Stopping the application

```bash
./scripts/stop.sh
```

This stops and removes all running containers.

### Available scripts

The `scripts/` directory contains shell scripts for common operations:

| Script | Description |
|---|---|
| `scripts/start.sh` | Build and start all containers, then run migrations |
| `scripts/stop.sh` | Stop and remove all containers |
| `scripts/test.sh` | Run the full test suite locally |

---

## How to Run the Tests

Tests require a local Python environment with dependencies installed.

### 1. Create and activate a virtual environment

```bash
python -m venv venv
source venv/bin/activate      # Linux/macOS
.\venv\Scripts\Activate.ps1   # Windows PowerShell
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the tests

```bash
pytest
```

### What is tested

The test suite covers three levels:

| Level | File | Approach |
|---|---|---|
| Domain entity | `tests/test_item_entity.py` | Unit tests — pure Python, no dependencies |
| Use cases | `tests/test_item_use_cases.py` | Unit tests — repository mocked with `MagicMock` |
| Endpoints | `tests/test_item_endpoints.py` | Integration tests — FastAPI `TestClient` against a real database |

> **Note:** Endpoint tests connect to the real PostgreSQL database configured in `.env`. Make sure the database is running before executing the full suite.

---

## Areas for Improvement

- **Test database isolation:** Endpoint tests share the same database across runs. Test data persists between executions and can cause false failures. A dedicated test database or a rollback fixture should be introduced.
- **Error handling standardization:** HTTP error responses are handled individually in each endpoint. A global exception handler would make error responses consistent across the API.
- **Missing endpoint test coverage:** `PUT` and `DELETE` endpoints are not covered by the current endpoint test suite.
- **No database seeding:** There is no mechanism to populate the database with initial data for development or testing purposes.
- **`update` endpoint status code:** The `PUT /items/{id}` endpoint returns `200` by default. Explicitly declaring the status code in the decorator would improve clarity.

---

## Known Errors

No confirmed unresolved errors are currently documented.

---

## Technologies Used

| Technology | Version | Purpose |
|---|---|---|
| Python | 3.11.9 | Primary language |
| FastAPI | 0.165.2 | Web framework |
| Uvicorn | 0.56.0 | ASGI server |
| PostgreSQL | 16 | Relational database |
| SQLAlchemy | 2.1.10 | ORM |
| Alembic | 1.20.1 | Database migrations |
| Pydantic | 2.14.4 | Data validation and schemas |
| Pytest | 9.2.0 | Test framework |
| psycopg2-binary | 2.9.13 | PostgreSQL driver |
| python-dotenv | 1.2.4 | Environment variable loading |
| Ruff | 0.17.6 | Linter and formatter |
| Docker | — | Containerization |
| Docker Compose | — | Multi-container orchestration |

---

## Decisions Made

### Clean Architecture

The project is structured in four layers: Domain, Application, Infrastructure, and Presentation. Dependencies always point inward — outer layers depend on inner layers, never the reverse. This separation makes it straightforward to swap implementations (e.g. replace PostgreSQL with another database) without touching business logic, and makes each layer independently testable.

### Repository Pattern

Data access is abstracted behind a repository interface defined in the Domain layer. The concrete SQLAlchemy implementation lives in Infrastructure. Use cases depend only on the interface, not the implementation — this is what allows use cases to be tested with mocks without touching the database.

### Dependency Injection via FastAPI `Depends`

Use cases are injected into endpoints through FastAPI's `Depends` mechanism. Provider functions in `src/infrastructure/dependencies.py` act as the composition root — they wire the concrete repository to the use case. This keeps the Presentation layer decoupled from Infrastructure.

### SQLAlchemy as ORM

SQLAlchemy was chosen for its maturity, flexibility, and widespread adoption in the Python ecosystem. Domain entities and SQLAlchemy models are kept as separate classes — this preserves the independence of the Domain layer from the persistence mechanism.

### Alembic for Migrations

Database schema changes are managed through Alembic migrations rather than relying on `create_all()`. This provides a versioned, auditable history of schema changes and supports safe production deployments and rollbacks.

### Pytest as Test Framework

Pytest was selected for its simplicity, readability, and ecosystem. The test suite uses three distinct levels: pure unit tests for domain logic, unit tests with mocks for use cases, and integration tests for endpoints. This combination validates both isolated behavior and real end-to-end interactions.

### Integration Tests for Endpoints

Endpoint tests use FastAPI's `TestClient` against a real database rather than mocking the full stack. This approach catches integration issues that mocks would miss — such as incorrect SQL queries, missing columns, or misconfigured dependency injection. The trade-off is that these tests require a running database and can be slower than fully mocked tests.

---

## Swagger API Documentation

Interactive API documentation is available at:

```
http://localhost:8001/docs
```

Swagger UI is generated automatically by FastAPI from the route definitions and Pydantic schemas. All available endpoints can be explored and tested directly from the browser.

> **Note:** The port is `8001` based on the current `docker-compose.yml` configuration. If you change the port mapping, update this URL accordingly.

---

## Environment Variables

Copy `.env.example` to `.env` and configure the following variables:

| Variable | Description |
|---|---|
| `DATABASE_URL` | Full connection string for the PostgreSQL database |

**Example format:**

```
DATABASE_URL=postgresql+psycopg2://user:password@localhost:5432/dbname
```

When running with Docker Compose, the host in `DATABASE_URL` inside the container must be `db` (the service name), not `localhost`. The `docker-compose.yml` sets this automatically via the `environment` section of the `app` service.

Never commit your `.env` file. It is listed in `.gitignore`.
