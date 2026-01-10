from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime
from pydantic import BaseModel


class TodoBase(SQLModel):
    """Base model for Todo with shared attributes."""
    title: str
    description: Optional[str] = None
    is_completed: bool = False


class Todo(TodoBase, table=True):
    """SQLModel for Todo table."""
    id: Optional[int] = Field(default=None, primary_key=True)
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)


class TodoCreate(TodoBase):
    """Schema for creating a new Todo."""
    pass


class TodoUpdate(SQLModel):
    """Schema for updating an existing Todo."""
    title: Optional[str] = None
    description: Optional[str] = None
    is_completed: Optional[bool] = None


class TodoResponse(TodoBase):
    """Schema for returning Todo data."""
    id: int
    created_at: datetime
    updated_at: datetime