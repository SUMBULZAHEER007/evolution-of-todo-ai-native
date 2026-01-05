"""
TaskList model for the In-Memory Todo Console Application.

This module defines the TaskList entity that manages a collection of Task objects.
"""

from typing import List, Optional
from .task import Task


class TaskList:
    """
    Represents a collection of tasks in the todo application.
    
    Attributes:
        tasks (List[Task]): List of Task objects
    """
    
    def __init__(self):
        """Initialize an empty TaskList."""
        self.tasks: List[Task] = []
        self._next_id = 1
    
    def add_task(self, title: str, description: Optional[str] = None) -> Task:
        """
        Add a new task to the list.
        
        Args:
            title (str): The title of the task
            description (Optional[str]): The description of the task
            
        Returns:
            Task: The newly created task
            
        Raises:
            ValueError: If title is empty
        """
        task = Task(self._next_id, title, description)
        self.tasks.append(task)
        self._next_id += 1
        return task
    
    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks in the list.
        
        Returns:
            List[Task]: List of all tasks
        """
        return self.tasks.copy()
    
    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Get a task by its ID.
        
        Args:
            task_id (int): The ID of the task to retrieve
            
        Returns:
            Optional[Task]: The task with the given ID, or None if not found
        """
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None
    
    def update_task(self, task_id: int, title: Optional[str] = None, 
                   description: Optional[str] = None) -> bool:
        """
        Update a task's title or description.
        
        Args:
            task_id (int): The ID of the task to update
            title (Optional[str]): New title for the task (if provided)
            description (Optional[str]): New description for the task (if provided)
            
        Returns:
            bool: True if the task was updated, False if task was not found
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return False
        
        if title is not None:
            task.update_title(title)
        if description is not None:
            task.update_description(description)
        
        return True
    
    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.
        
        Args:
            task_id (int): The ID of the task to delete
            
        Returns:
            bool: True if the task was deleted, False if task was not found
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return False
        
        self.tasks.remove(task)
        return True
    
    def mark_task_complete(self, task_id: int) -> bool:
        """
        Mark a task as complete.
        
        Args:
            task_id (int): The ID of the task to mark complete
            
        Returns:
            bool: True if the task was marked complete, False if task was not found
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return False
        
        task.mark_complete()
        return True
    
    def mark_task_incomplete(self, task_id: int) -> bool:
        """
        Mark a task as incomplete.
        
        Args:
            task_id (int): The ID of the task to mark incomplete
            
        Returns:
            bool: True if the task was marked incomplete, False if task was not found
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return False
        
        task.mark_incomplete()
        return True
    
    def get_next_id(self) -> int:
        """
        Get the next available ID for a new task.
        
        Returns:
            int: The next available ID
        """
        return self._next_id