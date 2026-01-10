# Phase 2 Specification – Full-Stack Web App

## Overview
Evolve the in-memory CLI todo application into a full-stack web application with persistent storage. This phase introduces a FastAPI backend with PostgreSQL database and a Next.js frontend.

## User Stories
1. As a user, I can view all my tasks in a web interface.
2. As a user, I can add a new task via the web interface.
3. As a user, I can update a task's title or description via the web interface.
4. As a user, I can delete a task via the web interface.
5. As a user, I can mark a task as complete/incomplete via the web interface.
6. As a user, I can see the status of all my tasks in real-time.

## Functional Requirements
- The system shall expose RESTful API endpoints for all task operations.
- The system shall store tasks persistently in a PostgreSQL database.
- The system shall provide a responsive web interface for task management.
- The system shall validate all incoming data according to defined schemas.
- The system shall handle errors gracefully and return appropriate HTTP status codes.
- The system shall support concurrent users accessing their tasks.

## Backend Requirements
- FastAPI framework for building the API
- SQLModel for database modeling and ORM operations
- Neon PostgreSQL database for persistent storage
- Async operations for improved performance
- Pydantic models for request/response validation
- Proper authentication and authorization (to be implemented in later phase)

## Frontend Requirements
- Next.js framework for the web application
- Responsive design compatible with desktop and mobile devices
- Real-time updates of task list when changes occur
- Intuitive UI for all task operations
- Error handling and user feedback

## API Endpoints
- GET /api/tasks - Retrieve all tasks
- POST /api/tasks - Create a new task
- GET /api/tasks/{id} - Retrieve a specific task
- PUT /api/tasks/{id} - Update a specific task
- DELETE /api/tasks/{id} - Delete a specific task
- PATCH /api/tasks/{id}/toggle-status - Toggle task completion status

## Data Model
- Task:
  - id: int (primary key, auto-generated)
  - title: str (required, max length 255)
  - description: Optional[str] (optional, max length 1000)
  - completed: bool (default false)
  - created_at: datetime (auto-generated)
  - updated_at: datetime (auto-generated, updates on change)

## Acceptance Criteria
- All API endpoints return appropriate HTTP status codes
- Data is persisted in the database and survives application restarts
- Frontend communicates with backend API to perform all operations
- Form inputs are validated both client-side and server-side
- Error states are handled gracefully in both frontend and backend
- The application supports multiple concurrent users (without authentication in this phase)

## Edge Cases
- Attempting to access a non-existent task returns 404
- Invalid input data returns 422 Unprocessable Entity
- Server errors return appropriate 5xx status codes
- Database connection failures are handled gracefully