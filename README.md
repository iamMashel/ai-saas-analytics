Here is a strong `README.md` for your project. You can paste it directly into your `README.md`.

````markdown
# AI SaaS Analytics Backend

A production-style backend project for learning and practicing SQL, PostgreSQL, FastAPI, SQLAlchemy, Alembic, Docker, and API-based analytics.

This project simulates the backend of an AI SaaS product. It stores users, plans, subscriptions, payments, documents, and usage events, then exposes analytics endpoints through a FastAPI API.

---

## Project Goal

The goal of this project is to build strong practical skills in:

- PostgreSQL database design
- SQL querying and analytics
- FastAPI backend development
- SQLAlchemy ORM usage
- Alembic database migrations
- Docker-based local development
- API testing with Swagger docs
- Production-style backend project structure

This project is designed as a learning lab for becoming proficient in backend engineering, data analytics, and AI SaaS system development.

---

## Tech Stack

| Tool | Purpose |
|---|---|
| PostgreSQL | Main relational database |
| Docker | Runs PostgreSQL in an isolated container |
| psql | Terminal tool for querying PostgreSQL |
| DBeaver | GUI tool for viewing and querying the database |
| Python | Backend programming language |
| FastAPI | API framework |
| SQLAlchemy | ORM for connecting Python to PostgreSQL |
| Alembic | Database migration tool |
| uv | Python package and environment manager |
| Uvicorn | ASGI server for running FastAPI |

---

## System Architecture

```text
Client / Browser / Swagger UI
        ↓
FastAPI Application
        ↓
SQLAlchemy ORM
        ↓
PostgreSQL Database
        ↑
Alembic Migrations
````

### Supporting Tools

```text
Docker     → runs PostgreSQL locally
psql       → terminal database access
DBeaver    → visual database management
VS Code    → code editor
uv         → Python environment and dependency management
```

---

## Features

Current features include:

* Dockerized PostgreSQL database
* SQLAlchemy database models
* Alembic migrations
* Seed data for testing
* FastAPI application structure
* User listing endpoint
* Analytics endpoints for:

  * Total users
  * Total revenue
  * Active MRR
  * Users by country
  * Most active users

---

## Database Domain

The project models a simple AI SaaS platform with these entities:

```text
users
plans
subscriptions
payments
documents
usage_events
```

Example business questions this project answers:

* How many users do we have?
* How much revenue has the startup made?
* What is the active monthly recurring revenue?
* Which countries have the most users?
* Which users are most active?
* Which users uploaded documents?
* Which plans are most common?
* Which users have not paid?
* Which file types are most common?

---

## Project Structure

```text
ai-saas-analytics/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── crud.py
│   └── routes/
│       ├── __init__.py
│       ├── users.py
│       └── analytics.py
├── alembic/
├── alembic.ini
├── docker-compose.yml
├── seed.py
├── pyproject.toml
├── uv.lock
├── .env.example
├── .gitignore
└── README.md
```

---

## Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/iamMashel/ai-saas-analytics.git
cd ai-saas-analytics
```

---

### 2. Install uv

If `uv` is not installed:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Then restart your terminal or run:

```bash
source ~/.bashrc
```

Check installation:

```bash
uv --version
```

---

### 3. Create the Python environment

```bash
uv venv
source .venv/bin/activate
```

Install dependencies:

```bash
uv sync
```

If dependencies are not already locked, install them manually:

```bash
uv add fastapi uvicorn sqlalchemy psycopg2-binary python-dotenv alembic pydantic
```

---

### 4. Create environment file

Create a `.env` file:

```bash
touch .env
```

Add:

```env
DATABASE_URL=postgresql://mashel:password@localhost:5433/ai_saas_analytics
```

A safe example file can also be stored as `.env.example`:

```env
DATABASE_URL=postgresql://username:password@localhost:5433/database_name
```

Do not commit the real `.env` file.

---

### 5. Start PostgreSQL with Docker

```bash
docker compose up -d
```

Check that the container is running:

```bash
docker ps
```

Expected container name:

```text
ai_saas_postgres
```

---

### 6. Test PostgreSQL connection

```bash
docker exec -it ai_saas_postgres psql -U mashel -d ai_saas_analytics
```

Inside `psql`, run:

```sql
\dt
```

Exit:

```sql
\q
```

---

### 7. Run Alembic migrations

```bash
uv run alembic upgrade head
```

This creates the database tables.

---

### 8. Seed the database

```bash
uv run python seed.py
```

This inserts sample users, plans, subscriptions, payments, documents, and usage events.

---

### 9. Run the FastAPI server

```bash
uv run uvicorn app.main:app --reload
```

Open the API:

```text
http://127.0.0.1:8000
```

Open Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

---

## API Endpoints

### Root

```http
GET /
```

Returns a basic health message.

Example response:

```json
{
  "message": "AI SaaS Analytics API is running",
  "docs": "/docs"
}
```

---

## Users

### List users

```http
GET /users/
```

Returns all users.

Example response:

```json
[
  {
    "id": 1,
    "full_name": "Mashel Odera",
    "email": "mashel@example.com",
    "country": "Kenya",
    "role": "AI Engineer"
  }
]
```

---

## Analytics

### Total users

```http
GET /analytics/total-users
```

Example response:

```json
{
  "total_users": 5
}
```

---

### Total revenue

```http
GET /analytics/revenue
```

Example response:

```json
{
  "total_revenue": 267.0
}
```

Equivalent SQL:

```sql
SELECT SUM(amount) AS total_revenue
FROM payments
WHERE status = 'paid';
```

---

### Active MRR

```http
GET /analytics/active-mrr
```

Example response:

```json
{
  "active_mrr": 267.0
}
```

Equivalent SQL:

```sql
SELECT SUM(plans.monthly_price) AS active_mrr
FROM subscriptions
JOIN plans
    ON subscriptions.plan_id = plans.id
WHERE subscriptions.status = 'active';
```

---

### Users by country

```http
GET /analytics/users-by-country
```

Example response:

```json
[
  {
    "country": "Kenya",
    "total_users": 3
  },
  {
    "country": "Uganda",
    "total_users": 1
  },
  {
    "country": "Tanzania",
    "total_users": 1
  }
]
```

Equivalent SQL:

```sql
SELECT country, COUNT(*) AS total_users
FROM users
GROUP BY country
ORDER BY total_users DESC;
```

---

### Most active users

```http
GET /analytics/most-active-users
```

Example response:

```json
[
  {
    "full_name": "Mashel Odera",
    "total_events": 3
  }
]
```

Equivalent SQL:

```sql
SELECT users.full_name, COUNT(usage_events.id) AS total_events
FROM usage_events
JOIN users
    ON usage_events.user_id = users.id
GROUP BY users.full_name
ORDER BY total_events DESC;
```

---

## Useful Commands

### Start database

```bash
docker compose up -d
```

### Stop database

```bash
docker compose down
```

### View running containers

```bash
docker ps
```

### Enter PostgreSQL

```bash
docker exec -it ai_saas_postgres psql -U mashel -d ai_saas_analytics
```

### Run migrations

```bash
uv run alembic upgrade head
```

### Create a new migration

```bash
uv run alembic revision --autogenerate -m "migration message"
```

### Run seed script

```bash
uv run python seed.py
```

### Start FastAPI

```bash
uv run uvicorn app.main:app --reload
```

### Open API docs

```text
http://127.0.0.1:8000/docs
```

---

## DBeaver Connection

Use these settings to connect DBeaver to the Docker PostgreSQL database:

```text
Host: localhost
Port: 5433
Database: ai_saas_analytics
Username: mashel
Password: password
```

---

## SQL Practice Examples

### View all users

```sql
SELECT *
FROM users;
```

### Count users by country

```sql
SELECT country, COUNT(*) AS total_users
FROM users
GROUP BY country
ORDER BY total_users DESC;
```

### Calculate paid revenue

```sql
SELECT SUM(amount) AS total_revenue
FROM payments
WHERE status = 'paid';
```

### Find active subscriptions

```sql
SELECT users.full_name, plans.plan_name, subscriptions.status
FROM subscriptions
JOIN users
    ON subscriptions.user_id = users.id
JOIN plans
    ON subscriptions.plan_id = plans.id
WHERE subscriptions.status = 'active';
```

### Find users with no payments

```sql
SELECT users.full_name
FROM users
LEFT JOIN payments
    ON users.id = payments.user_id
WHERE payments.id IS NULL;
```

---

## Learning Objectives

This project is designed to help develop proficiency in:

### SQL

* `SELECT`
* `WHERE`
* `ORDER BY`
* `LIMIT`
* `DISTINCT`
* `LIKE`
* `COUNT`
* `SUM`
* `AVG`
* `GROUP BY`
* `HAVING`
* `JOIN`
* `LEFT JOIN`
* Subqueries
* CTEs
* Window functions
* Indexes
* Query performance

### Backend Engineering

* FastAPI routing
* Dependency injection
* Database sessions
* SQLAlchemy models
* API response design
* Environment variables
* Project structure

### Database Engineering

* Schema design
* Primary keys
* Foreign keys
* Relationships
* Migrations
* Seed data
* Data modeling
* Analytics queries

### Production Foundations

* Dockerized database
* Environment-based config
* Migration workflow
* Clean project structure
* Git/GitHub workflow
* API documentation
* Reproducible local development

---

## Future Improvements

Planned improvements:

* Add POST endpoints for creating users, payments, and documents
* Add Pydantic request and response schemas
* Add pagination
* Add filtering and sorting
* Add indexes for performance
* Add more advanced analytics endpoints
* Add unit tests with pytest
* Add Dockerfile for the FastAPI app
* Add full Docker Compose setup for API + database
* Add GitHub Actions CI
* Add authentication
* Add role-based access control
* Add frontend dashboard
* Add charts for revenue, MRR, users, and usage events
* Add RAG-specific analytics for documents, chunks, searches, and feedback

---

## Portfolio Value

This project demonstrates practical backend and data skills:

* Designing a relational database for a SaaS product
* Writing SQL queries for business analytics
* Building API endpoints around database queries
* Using Docker for local development
* Managing schema changes with Alembic
* Connecting Python applications to PostgreSQL
* Structuring a backend project professionally

It is suitable as a portfolio project for roles such as:

* Data Analyst
* Backend Developer
* Python Developer
* AI Engineer
* Full-Stack AI Engineer
* Startup Data Scientist
* Technical Data Specialist

---

## Author

Mashel Odera

* GitHub: [iamMashel](https://github.com/iamMashel)
* LinkedIn: [Mashel Odera](https://www.linkedin.com/in/mashelodera)

---

## License

This project is for learning and portfolio development.


