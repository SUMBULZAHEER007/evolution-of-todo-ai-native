# Todo Backend API

This is the backend component of the Todo application, built with FastAPI and SQLModel.

## Features

- RESTful API endpoints for todo management
- Async operations for improved performance
- SQLModel for database modeling
- Neon PostgreSQL database integration
- Pydantic for request/response validation

## Setup

1. Install dependencies:
   ```bash
   uv pip install -r requirements.txt
   ```

2. Set up environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with your database credentials
   ```

3. Run the application:
   ```bash
   uv run uvicorn app.main:app --reload
   ```

## API Endpoints

- `GET /api/v1/todos/` - Get all todos
- `POST /api/v1/todos/` - Create a new todo
- `GET /api/v1/todos/{id}` - Get a specific todo
- `PUT /api/v1/todos/{id}` - Update a specific todo
- `DELETE /api/v1/todos/{id}` - Delete a specific todo

## Development

To run tests:
```bash
uv run pytest
```

## Database Migrations

This project uses Alembic for database migrations. To create a new migration:
```bash
alembic revision --autogenerate -m "Description of changes"
```

To apply migrations:
```bash
alembic upgrade head
```