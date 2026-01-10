# Phase 2 Technical Plan – Full-Stack Web App

## Architecture Overview
- Monorepo structure with separate backend and frontend applications
- Backend: FastAPI application with SQLModel ORM
- Database: Neon PostgreSQL
- Frontend: Next.js application
- Communication: REST API over HTTP

## Monorepo Structure
```
hackathon-ii-todo/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py              # FastAPI app entry point
│   │   ├── api/
│   │   │   ├── __init__.py
│   │   │   ├── deps.py          # Dependency injection
│   │   │   └── routes/
│   │   │       ├── __init__.py
│   │   │       └── tasks.py     # Task API routes
│   │   ├── models/
│   │   │   ├── __init__.py
│   │   │   ├── base.py          # Base SQLModel
│   │   │   └── task.py          # Task model
│   │   ├── schemas/
│   │   │   ├── __init__.py
│   │   │   ├── task.py          # Pydantic schemas
│   │   │   └── common.py        # Common schemas
│   │   ├── database/
│   │   │   ├── __init__.py
│   │   │   └── session.py       # Database session management
│   │   └── core/
│   │       ├── __init__.py
│   │       ├── config.py        # Configuration settings
│   │       └── security.py      # Security utilities
│   ├── tests/
│   │   ├── __init__.py
│   │   ├── conftest.py          # Test configuration
│   │   ├── test_main.py         # Main app tests
│   │   └── api/
│   │       ├── __init__.py
│   │       └── test_tasks.py    # Task API tests
│   ├── alembic/
│   │   ├── versions/            # Migration files
│   │   └── env.py               # Alembic configuration
│   ├── alembic.ini              # Alembic settings
│   ├── requirements.txt         # Python dependencies
│   └── pyproject.toml           # Project metadata and build settings
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── pages/
│   │   │   ├── index.tsx        # Home page with task list
│   │   │   ├── _app.tsx         # App wrapper
│   │   │   └── api/
│   │   │       └── tasks.ts     # API client functions
│   │   ├── components/
│   │   │   ├── TaskItem.tsx     # Individual task component
│   │   │   ├── TaskForm.tsx     # Task creation/update form
│   │   │   └── Layout.tsx       # Page layout
│   │   ├── hooks/
│   │   │   └── useTasks.ts      # Custom hook for task operations
│   │   ├── styles/
│   │   │   └── globals.css      # Global styles
│   │   └── types/
│   │       └── task.ts          # TypeScript types
│   ├── package.json             # Node.js dependencies
│   ├── tsconfig.json            # TypeScript configuration
│   └── next.config.js           # Next.js configuration
├── docker-compose.yml           # Docker configuration for local development
├── .gitignore
├── README.md
└── pyproject.toml               # Root project configuration
```

## Backend Architecture
- FastAPI application with async endpoints
- SQLModel for database models and migrations
- Pydantic for request/response validation
- Dependency injection for database sessions
- Alembic for database migrations

### Key Components
- **Models**: SQLModel classes that map to database tables
- **Schemas**: Pydantic models for API request/response validation
- **Routes**: API endpoints organized by domain
- **Database**: Session management and engine configuration
- **Core**: Configuration, security, and utility functions

## Frontend Architecture
- Next.js application with TypeScript
- React components for UI elements
- Custom hooks for data fetching and state management
- API client for communicating with backend

### Key Components
- **Pages**: Next.js pages for routing
- **Components**: Reusable UI components
- **Hooks**: Custom React hooks for business logic
- **Types**: TypeScript definitions for API responses
- **API Client**: Functions for making HTTP requests to backend

## Database Schema
```sql
CREATE TABLE tasks (
    id SERIAL PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    description TEXT,
    completed BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);
```

## API Design
- RESTful endpoints following standard conventions
- Consistent response format
- Proper HTTP status codes
- Comprehensive error handling

### Response Format
```json
{
  "data": {},
  "message": "Success message",
  "error": null
}
```

### Error Format
```json
{
  "data": null,
  "message": "Error message",
  "error": {
    "type": "ErrorType",
    "details": {}
  }
}
```

## Communication Protocol
- Frontend communicates with backend via REST API
- JSON format for request/response bodies
- Standard HTTP methods (GET, POST, PUT, DELETE, PATCH)
- Authentication headers (to be implemented in later phase)

## Technology Stack
- **Backend**: Python 3.13, FastAPI, SQLModel, PostgreSQL
- **Frontend**: Next.js, React, TypeScript
- **Database**: Neon PostgreSQL
- **Package Managers**: UV (Python), npm/pnpm (Node.js)
- **Development**: Docker, docker-compose for local development

## Deployment Strategy
- Containerized applications using Docker
- Separate deployments for frontend and backend
- Environment-specific configurations
- CI/CD pipeline for automated testing and deployment

## Security Considerations
- Input validation on both frontend and backend
- SQL injection prevention through ORM
- Proper error message handling to avoid information disclosure
- CORS configuration for frontend/backend communication