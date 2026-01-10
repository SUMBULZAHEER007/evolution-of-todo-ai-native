from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import sqlite3
import json
from datetime import datetime

# In-memory storage for todos (as a fallback)
todos_db = []
todo_id_counter = 1

class TodoBase(BaseModel):
    title: str
    description: Optional[str] = None
    is_completed: bool = False

class TodoCreate(TodoBase):
    pass

class TodoUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    is_completed: Optional[bool] = None

class TodoResponse(TodoBase):
    id: int
    created_at: datetime
    updated_at: datetime


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifecycle manager for the app."""
    # Initialize database or other resources
    yield
    # Cleanup on shutdown if needed
    pass


app = FastAPI(
    title="Todo API - Simplified",
    description="A simplified todo API built with FastAPI",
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


@app.get("/")
async def root():
    """Root endpoint for the API."""
    return {
        "message": "Welcome to the Simplified Todo API!",
        "documentation": "/docs for API documentation"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "version": "1.0.0"}


@app.post("/api/v1/todos/", response_model=TodoResponse, status_code=201)
async def create_todo(todo: TodoCreate):
    """Create a new todo item."""
    global todo_id_counter
    
    new_todo = TodoResponse(
        id=todo_id_counter,
        title=todo.title,
        description=todo.description,
        is_completed=todo.is_completed,
        created_at=datetime.now(),
        updated_at=datetime.now()
    )
    
    todos_db.append(new_todo)
    todo_id_counter += 1
    
    return new_todo


@app.get("/api/v1/todos/", response_model=List[TodoResponse])
async def read_todos(skip: int = 0, limit: int = 100):
    """Retrieve all todo items."""
    return todos_db[skip:skip+limit]


@app.get("/api/v1/todos/{todo_id}", response_model=TodoResponse)
async def read_todo(todo_id: int):
    """Retrieve a specific todo item by ID."""
    for todo in todos_db:
        if todo.id == todo_id:
            return todo
    raise HTTPException(status_code=404, detail="Todo not found")


@app.put("/api/v1/todos/{todo_id}", response_model=TodoResponse)
async def update_todo(todo_id: int, todo_update: TodoUpdate):
    """Update a specific todo item by ID."""
    for i, todo in enumerate(todos_db):
        if todo.id == todo_id:
            update_data = todo_update.dict(exclude_unset=True)
            updated_todo = todo.copy(update=update_data)
            updated_todo.updated_at = datetime.now()
            todos_db[i] = updated_todo
            return updated_todo
    raise HTTPException(status_code=404, detail="Todo not found")


@app.delete("/api/v1/todos/{todo_id}")
async def delete_todo(todo_id: int):
    """Delete a specific todo item by ID."""
    for i, todo in enumerate(todos_db):
        if todo.id == todo_id:
            del todos_db[i]
            return {"message": "Todo deleted successfully"}
    raise HTTPException(status_code=404, detail="Todo not found")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "simple_app:app",
        host="0.0.0.0",
        port=8000,
        reload=True  # Enable hot reloading during development
    )