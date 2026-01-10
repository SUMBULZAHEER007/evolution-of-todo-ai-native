"""
Todo Application - Hackathon II Backend

This application follows a phased approach as outlined in the hackathon requirements:
- Phase 1: In-Memory CLI Todo with Python 3.13
- Phase 2: Full-Stack Evolution with FastAPI, Next.js, and Neon DB
- Phase 3: AI-Native Integration using LangGraph and Urdu/English support

This main.py file serves as the entry point for the FastAPI backend.
"""

from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes.todos import router as todos_router
from app.api.routes.chat import router as chat_router
from app.database.session import engine
from app.models.todo import Todo
from sqlmodel import SQLModel


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Create database tables on startup."""
    # Create database tables
    SQLModel.metadata.create_all(bind=engine)
    yield
    # Cleanup on shutdown if needed
    pass


app = FastAPI(
    title="Todo API - Hackathon II",
    description="A comprehensive todo API built with FastAPI, SQLModel, and AI integration",
    version="3.0.0",  # Reflecting all three phases
    lifespan=lifespan
)

# Configure CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    # Expose headers for client-side access
    expose_headers=["Access-Control-Allow-Origin"]
)

# Include API routes
app.include_router(todos_router, prefix="/api/v1", tags=["todos"])
app.include_router(chat_router, prefix="/api/v1", tags=["chat"])


@app.get("/")
async def root():
    """Root endpoint for the API."""
    return {
        "message": "Welcome to the Todo API - Hackathon II!",
        "phases": {
            "phase_1": "In-Memory CLI Todo with Python 3.13",
            "phase_2": "Full-Stack Evolution with FastAPI, Next.js, and Neon DB",
            "phase_3": "AI-Native Integration using LangGraph and Urdu/English support"
        },
        "documentation": "/docs for API documentation"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "version": "3.0.0"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True  # Enable hot reloading during development
    )
