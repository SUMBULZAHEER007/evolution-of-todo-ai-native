"""
Task model for the In-Memory Todo Console Application.

This module defines the Task entity with its properties and validation rules.
"""

from typing import Optional


class Task:
    """
    Represents a single task in the todo application.
    
    Attributes:
        id (int): Unique identifier for the task
        title (str): The main description of the task
        description (Optional[str]): Additional details about the task
        completed (bool): Status of the task completion
    """
    
    def __init__(self, task_id: int, title: str, description: Optional[str] = None):
        """
        Initialize a new Task instance.
        
        Args:
            task_id (int): Unique identifier for the task (positive integer)
            title (str): The main description of the task (non-empty)
            description (Optional[str]): Additional details about the task
            
        Raises:
            ValueError: If task_id is not a positive integer or title is empty
        """
        if not isinstance(task_id, int) or task_id <= 0:
            raise ValueError("Task ID must be a positive integer")
        
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Task title must be a non-empty string")
        
        self.id = task_id
        self.title = title.strip()
        self.description = description.strip() if description else None
        self.completed = False
    
    def mark_complete(self):
        """Mark the task as complete."""
        self.completed = True
    
    def mark_incomplete(self):
        """Mark the task as incomplete."""
        self.completed = False
    
    def update_title(self, new_title: str):
        """
        Update the task title.
        
        Args:
            new_title (str): New title for the task (non-empty)
            
        Raises:
            ValueError: If new_title is empty
        """
        if not isinstance(new_title, str) or not new_title.strip():
            raise ValueError("Task title must be a non-empty string")
        
        self.title = new_title.strip()
    
    def update_description(self, new_description: Optional[str]):
        """
        Update the task description.
        
        Args:
            new_description (Optional[str]): New description for the task
        """
        if new_description is not None:
            self.description = new_description.strip()
        else:
            self.description = None
    
    def to_dict(self):
        """
        Convert the task to a dictionary representation.
        
        Returns:
            dict: Dictionary representation of the task
        """
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'completed': self.completed
        }
    
    def __str__(self):
        """
        String representation of the task.
        
        Returns:
            str: Formatted string representation of the task
        """
        status = "✓" if self.completed else "○"
        desc = f" - {self.description}" if self.description else ""
        return f"[{status}] {self.id}. {self.title}{desc}"
    
    def __repr__(self):
        """
        Developer-friendly string representation of the task.
        
        Returns:
            str: Developer-friendly string representation
        """
        return f"Task(id={self.id}, title='{self.title}', completed={self.completed})"