"""
Todo Service for the backend application.

This module provides business logic for todo operations
that can be used by both the API endpoints and the AI agent.
"""

from typing import List, Optional
from sqlmodel import Session, select
from app.models.todo import Todo, TodoCreate, TodoUpdate, TodoResponse


class TodoService:
    """
    Service class for handling todo operations.
    """
    
    def __init__(self, session: Session):
        self.session = session
    
    def create_todo(self, todo_create: TodoCreate) -> TodoResponse:
        """
        Create a new todo item.
        
        Args:
            todo_create: The todo data to create
            
        Returns:
            The created todo as a TodoResponse
        """
        # Create a Todo instance from the input
        todo = Todo.model_validate(todo_create)
        
        # Add to the session and commit
        self.session.add(todo)
        self.session.commit()
        self.session.refresh(todo)
        
        # Return as TodoResponse
        return TodoResponse.model_validate(todo)
    
    def get_todos(self, skip: int = 0, limit: int = 100) -> List[TodoResponse]:
        """
        Get a list of todos.
        
        Args:
            skip: Number of records to skip
            limit: Maximum number of records to return
            
        Returns:
            List of TodoResponse objects
        """
        statement = select(Todo).offset(skip).limit(limit)
        results = self.session.exec(statement)
        todos = results.all()
        return [TodoResponse.model_validate(todo) for todo in todos]
    
    def get_todo(self, todo_id: int) -> Optional[TodoResponse]:
        """
        Get a specific todo by ID.
        
        Args:
            todo_id: The ID of the todo to retrieve
            
        Returns:
            TodoResponse if found, None otherwise
        """
        statement = select(Todo).where(Todo.id == todo_id)
        todo = self.session.exec(statement).first()
        if todo:
            return TodoResponse.model_validate(todo)
        return None
    
    def update_todo(self, todo_id: int, todo_update: TodoUpdate) -> Optional[TodoResponse]:
        """
        Update a specific todo.
        
        Args:
            todo_id: The ID of the todo to update
            todo_update: The update data
            
        Returns:
            Updated TodoResponse if successful, None if not found
        """
        # Get the existing todo
        statement = select(Todo).where(Todo.id == todo_id)
        todo = self.session.exec(statement).first()
        if not todo:
            return None
        
        # Update the fields that were provided
        update_data = todo_update.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(todo, field, value)
        
        # Commit the changes
        self.session.add(todo)
        self.session.commit()
        self.session.refresh(todo)
        
        # Return as TodoResponse
        return TodoResponse.model_validate(todo)
    
    def delete_todo(self, todo_id: int) -> bool:
        """
        Delete a specific todo.
        
        Args:
            todo_id: The ID of the todo to delete
            
        Returns:
            True if deletion was successful, False if not found
        """
        statement = select(Todo).where(Todo.id == todo_id)
        todo = self.session.exec(statement).first()
        if not todo:
            return False
        
        self.session.delete(todo)
        self.session.commit()
        return True