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
    title="Todo API",
    description="A simple todo API built with FastAPI and SQLModel",
    version="1.0.0",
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
    return {"message": "Welcome to the Todo API!"}


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}