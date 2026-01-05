"""
TaskService for the In-Memory Todo Console Application.

This module provides the business logic for managing tasks.
"""

from typing import List, Optional
from ..models.task import Task
from ..models.task_list import TaskList


class TaskService:
    """
    Service class that provides business logic for task management.
    
    Attributes:
        task_list (TaskList): The collection of tasks managed by this service
    """
    
    def __init__(self):
        """Initialize the TaskService with an empty TaskList."""
        self.task_list = TaskList()
    
    def add_task(self, title: str, description: Optional[str] = None) -> Task:
        """
        Add a new task.
        
        Args:
            title (str): The title of the task
            description (Optional[str]): The description of the task
            
        Returns:
            Task: The newly created task
            
        Raises:
            ValueError: If title is empty
        """
        return self.task_list.add_task(title, description)
    
    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks.
        
        Returns:
            List[Task]: List of all tasks
        """
        return self.task_list.get_all_tasks()
    
    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Get a task by its ID.
        
        Args:
            task_id (int): The ID of the task to retrieve
            
        Returns:
            Optional[Task]: The task with the given ID, or None if not found
        """
        return self.task_list.get_task_by_id(task_id)
    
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
        return self.task_list.update_task(task_id, title, description)
    
    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.
        
        Args:
            task_id (int): The ID of the task to delete
            
        Returns:
            bool: True if the task was deleted, False if task was not found
        """
        return self.task_list.delete_task(task_id)
    
    def mark_task_complete(self, task_id: int) -> bool:
        """
        Mark a task as complete.
        
        Args:
            task_id (int): The ID of the task to mark complete
            
        Returns:
            bool: True if the task was marked complete, False if task was not found
        """
        return self.task_list.mark_task_complete(task_id)
    
    def mark_task_incomplete(self, task_id: int) -> bool:
        """
        Mark a task as incomplete.
        
        Args:
            task_id (int): The ID of the task to mark incomplete
            
        Returns:
            bool: True if the task was marked incomplete, False if task was not found
        """
        return self.task_list.mark_task_incomplete(task_id)
    
    def get_next_task_id(self) -> int:
        """
        Get the next available ID for a new task.
        
        Returns:
            int: The next available ID
        """
        return self.task_list.get_next_id()