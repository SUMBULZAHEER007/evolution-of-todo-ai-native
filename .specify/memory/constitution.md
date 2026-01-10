# Hackathon II - The Evolution of Todo Constitution

## Core Principles

### I. Python 3.13 Modern Standards
All code must utilize Python 3.13+ features where beneficial, including latest syntax, performance improvements, and standard library enhancements. Type hinting is mandatory for all public interfaces.

### II. Web API Interface
Every functionality must be accessible via RESTful HTTP endpoints. Standard API protocols: JSON request/response bodies, proper HTTP status codes, and consistent error handling. Support both machine and human consumption.

### III. Test-First (NON-NEGOTIABLE)
Test-driven development is mandatory: Tests written first → User stories validated → Tests fail initially → Then implement functionality. Strict Red-Green-Refactor cycle enforcement.

### IV. Clean Architecture
Maintain separation of concerns with clear boundaries between presentation (API), business logic (domain), and infrastructure (database). Dependencies flow inward only.

### V. Spec-Driven Consistency
All implementations must strictly follow the defined specifications. Any deviation requires specification update first, then implementation changes.

### VI. Persistent Storage
For Phase 2 and onwards, all data must be stored in a persistent database (PostgreSQL). No in-memory storage for production functionality.

### VII. Async Operations
Leverage async/await patterns for I/O-bound operations to improve scalability and performance.

### VIII. AI Integration
For Phase 3 and onwards, integrate AI capabilities using modern frameworks like LangGraph or OpenAI Agents SDK. Ensure AI tools properly interface with existing business logic.

## Technology Stack Requirements
- Python 3.13+
- FastAPI for web framework
- SQLModel for ORM/database modeling
- Pydantic for data validation
- Neon PostgreSQL for database
- Next.js for frontend framework
- LangGraph or OpenAI Agents SDK for AI capabilities
- UV package manager
- Type hinting throughout
- Clean architecture patterns
- Proper error handling and validation

## Development Workflow
- Follow Spec-Kit Plus methodology: Specify → Plan → Tasks → Implement
- All changes must have corresponding tests
- Code reviews required for all pull requests
- Maintain backward compatibility where possible

## Governance
This constitution supersedes all other development practices. Any amendments require formal documentation, team approval, and migration planning.

**Version**: 3.0.0 | **Ratified**: 2026-01-10 | **Last Amended**: 2026-01-10
