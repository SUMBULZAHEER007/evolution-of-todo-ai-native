from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime
from pydantic import BaseModel


# Database model
class Todo(SQLModel, table=True):
    """SQLModel for Todo table."""
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    description: Optional[str] = None
    is_completed: bool = False
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)


# Request/Response schemas (using Pydantic)
class TodoCreate(BaseModel):
    """Schema for creating a new Todo."""
    title: str
    description: Optional[str] = None
    is_completed: bool = False


class TodoUpdate(BaseModel):
    """Schema for updating an existing Todo."""
    title: Optional[str] = None
    description: Optional[str] = None
    is_completed: Optional[bool] = None


class TodoResponse(BaseModel):
    """Schema for returning Todo data."""
    id: int
    title: str
    description: Optional[str]
    is_completed: bool
    created_at: datetime
    updated_at: datetime