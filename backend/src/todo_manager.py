"""
Todo Manager for Phase 1: In-Memory CLI Todo with Python 3.13

This module contains the business logic for todo operations
using in-memory storage.
"""

from typing import List, Optional
from datetime import datetime
from .models.todo import Todo


class TodoManager:
    """
    Manages todo operations using in-memory storage.
    """
    
    def __init__(self):
        self.todos: List[Todo] = []
        self._next_id = 1
    
    def add_todo(self, title: str, description: Optional[str] = None) -> Todo:
        """
        Add a new todo item.
        
        Args:
            title: The title of the todo
            description: Optional description of the todo
            
        Returns:
            The created Todo object
        """
        todo = Todo(
            id=self._next_id,
            title=title,
            description=description,
            is_completed=False,
            created_at=datetime.now(),
            updated_at=datetime.now()
        )
        self.todos.append(todo)
        self._next_id += 1
        return todo
    
    def list_todos(self) -> List[Todo]:
        """
        List all todo items.
        
        Returns:
            List of all Todo objects
        """
        return self.todos
    
    def get_todo(self, todo_id: int) -> Optional[Todo]:
        """
        Get a specific todo by ID.
        
        Args:
            todo_id: The ID of the todo to retrieve
            
        Returns:
            Todo object if found, None otherwise
        """
        for todo in self.todos:
            if todo.id == todo_id:
                return todo
        return None
    
    def update_todo(self, 
                    todo_id: int, 
                    title: Optional[str] = None, 
                    description: Optional[str] = None, 
                    is_completed: Optional[bool] = None) -> Optional[Todo]:
        """
        Update a specific todo item.
        
        Args:
            todo_id: The ID of the todo to update
            title: New title (optional)
            description: New description (optional)
            is_completed: New completion status (optional)
            
        Returns:
            Updated Todo object if found, None otherwise
        """
        todo = self.get_todo(todo_id)
        if not todo:
            return None
        
        if title is not None:
            todo.title = title
        if description is not None:
            todo.description = description
        if is_completed is not None:
            todo.is_completed = is_completed
        
        todo.updated_at = datetime.now()
        return todo
    
    def delete_todo(self, todo_id: int) -> bool:
        """
        Delete a specific todo item.
        
        Args:
            todo_id: The ID of the todo to delete
            
        Returns:
            True if deletion was successful, False if not found
        """
        todo = self.get_todo(todo_id)
        if todo:
            self.todos.remove(todo)
            return True
        return False
    
    def mark_complete(self, todo_id: int) -> bool:
        """
        Mark a specific todo as complete.
        
        Args:
            todo_id: The ID of the todo to mark complete
            
        Returns:
            True if successful, False if not found
        """
        todo = self.update_todo(todo_id, is_completed=True)
        return todo is not None