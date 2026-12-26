# Expense Tracker API

A RESTful API for managing personal expenses.

Built using Python and FastAPI.

## Features

- Create expenses
- Retrieve expenses
- Update expenses
- Delete expenses
- Automatic expense ID generation
- Input validation
- Error handling
- Automated API testing

## Advanced Features

- MySQL database persistence
- SQLAlchemy ORM integration
- Automatic expense ID generation
- Expense filtering by title
- Expense filtering by amount
- Pagination
- Sorting
- Database transaction management
- Database error handling
- Database Migrations

## User Management

The Expense Tracker API supports:

- User registration
- Email validation
- Password hashing with Argon2
- Duplicate email prevention
- MySQL-backed user accounts

### Registration Endpoint

POST /users/register

Example request:

{
    "email": "user@example.com",
    "password": "ExamplePassword123!"
}

Authentication and user-specific expense access
will be implemented in the next development stage.

## Database Migrations

This project uses Alembic to manage database schema changes.

### Check the current migration

```bash
python -m alembic current
```

### Apply pending migrations

```bash
python -m alembic upgrade head
```

### View migration history

```bash
python -m alembic history
```

### Generate a new migration

```bash
python -m alembic revision --autogenerate -m "migration description"
```

Review generated migration scripts before applying them.

The database credentials are loaded from the local `.env` file.

## Technologies

- Python
- FastAPI
- Pydantic
- Pytest
- HTTPX

## Project Structure

- app/main.py: Application entry point
- app/routers/: API endpoints
- app/schemas/: Data validation
- app/services/: Business logic
- tests/: Automated tests

## Installation

Clone the repository:

git clone https://github.com/Dappyjr/expense-tracker-api.git

Navigate to the project:

cd expense-tracker-api

Create a virtual environment:

python -m venv venv

Activate it on Windows using Git Bash:

source venv/Scripts/activate

Install dependencies:

python -m pip install -r requirements.txt

## Running the Application

python -m uvicorn app.main:app --reload

API documentation:

http://127.0.0.1:8000/docs

## Running Tests

python -m pytest -v

## API Endpoints

GET /expenses

POST /expenses

PUT /expenses/{expense_id}

DELETE /expenses/{expense_id}

## Current Limitations

- Expenses are stored in memory.
- Data is lost when the application restarts.
- Authentication is not yet implemented.

## Upcoming Features

- User authentication
- Expense categories
- Monthly expense reports
