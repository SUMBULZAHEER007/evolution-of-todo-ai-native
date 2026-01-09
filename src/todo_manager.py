import sys
import os
from typing import List, Optional

# Add the src directory to the path to import modules
sys.path.insert(0, os.path.dirname(__file__))

from models.todo import Task


class TodoManager:
    """
    Manages todo tasks in memory with CRUD operations.
    """

    def __init__(self):
        self._tasks: List[Task] = []
        self._next_id: int = 1

    def _get_next_id(self) -> int:
        """Get the next available ID for a new task."""
        next_id = self._next_id
        self._next_id += 1
        return next_id

    def add_task(self, title: str, description: Optional[str] = None) -> Task:
        """
        Add a new task with the given title and optional description.

        Args:
            title: The title of the task
            description: Optional description of the task

        Returns:
            The newly created Task object
        """
        task = Task(
            id=self._get_next_id(),
            title=title,
            description=description
        )
        self._tasks.append(task)
        return task

    def get_tasks(self) -> List[Task]:
        """
        Get all tasks.

        Returns:
            List of all Task objects
        """
        return self._tasks.copy()  # Return a copy to prevent external modification

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Get a task by its ID.

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            The Task object if found, None otherwise
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> Optional[Task]:
        """
        Update a task with the given ID.

        Args:
            task_id: The ID of the task to update
            title: New title (optional)
            description: New description (optional)

        Returns:
            The updated Task object if found, None otherwise
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return None

        if title is not None:
            task.title = title
        if description is not None:
            task.description = description

        return task

    def delete_task(self, task_id: int) -> Optional[Task]:
        """
        Delete a task with the given ID.

        Args:
            task_id: The ID of the task to delete

        Returns:
            The deleted Task object if found, None otherwise
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return None

        self._tasks.remove(task)
        return task

    def toggle_task_status(self, task_id: int) -> Optional[Task]:
        """
        Toggle the completion status of a task with the given ID.

        Args:
            task_id: The ID of the task to toggle

        Returns:
            The updated Task object if found, None otherwise
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return None

        task.completed = not task.completed
        return task