"""
Validation service module for the todo application.

This module handles all input validation and confirmation prompts for the todo application,
ensuring that all operations are validated before reaching the persistence layer.
"""
from typing import Tuple, List, Dict, Any
from datetime import datetime


class Task:
    """Task entity for validation purposes."""
    def __init__(self, id: int, title: str, completed: bool, created_at: str):
        self.id = id
        self.title = title
        self.completed = completed
        self.created_at = created_at


def validate_task_title(title: str) -> Tuple[bool, str]:
    """
    Validates a task title according to business rules.
    
    Args:
        title: The task title to validate
        
    Returns:
        Tuple of (is_valid, error_message)
        - is_valid: True if title is valid, False otherwise
        - error_message: Descriptive message if validation fails, empty string if valid
    """
    # Check if title is empty
    if not title:
        return False, "Error: Task title cannot be empty"
    
    # Check if title contains only whitespace
    if title.isspace():
        return False, "Error: Task title cannot contain only whitespace"
    
    # Check if title is too long (more than 1000 characters)
    if len(title) > 1000:
        return False, "Error: Task title is too long (maximum 1000 characters)"
    
    return True, ""


def validate_task_id_exists(task_id: int, tasks: List[Task]) -> Tuple[bool, str]:
    """
    Validates that a task ID exists in the current task list.
    
    Args:
        task_id: The task ID to validate
        tasks: Current list of tasks to check against
        
    Returns:
        Tuple of (is_valid, error_message)
        - is_valid: True if ID exists, False otherwise
        - error_message: Descriptive message if validation fails, empty string if valid
    """
    # Check if task_id is a positive integer
    if task_id <= 0:
        return False, f"Error: Task ID must be a positive integer, got {task_id}"
    
    # Check if the task exists in the list
    for task in tasks:
        if task.id == task_id:
            return True, ""
    
    return False, f"Error: Task with ID {task_id} does not exist"


def validate_duplicate_title(title: str, tasks: List[Task]) -> Tuple[bool, str]:
    """
    Validates that a task title is not a duplicate of existing titles.
    
    Args:
        title: The task title to validate
        tasks: Current list of tasks to check against
        
    Returns:
        Tuple of (is_valid, error_message)
        - is_valid: True if title is not duplicate, False otherwise
        - error_message: Descriptive message if validation fails, empty string if valid
    """
    for task in tasks:
        if task.title == title:
            return False, f"Error: Task with title '{title}' already exists"
    
    return True, ""


def get_confirmation(message: str) -> bool:
    """
    Prompts the user for confirmation before executing a potentially destructive operation.
    
    Args:
        message: The confirmation message to display
        
    Returns:
        True if user confirms, False if user declines
    """
    print(f"{message} (y/n): ", end="", flush=True)
    try:
        response = input().strip().lower()
        return response in ['y', 'yes', '1', 'true', 't']
    except KeyboardInterrupt:
        print("\nOperation cancelled by user.")
        return False


def validate_task_operation(operation: str, params: Dict[str, Any], tasks: List[Task]) -> Tuple[bool, str]:
    """
    Validates a complete task operation based on operation type and parameters.
    
    Args:
        operation: The type of operation ("add", "update", "delete", "toggle")
        params: Parameters for the operation
        tasks: Current list of tasks to validate against
        
    Returns:
        Tuple of (is_valid, error_message)
        - is_valid: True if operation is valid, False otherwise
        - error_message: Descriptive message if validation fails, empty string if valid
    """
    if operation == "add":
        # For add operation, validate the title
        title = params.get("title", "")
        return validate_task_title(title)
    
    elif operation == "update":
        # For update operation, validate ID exists and new title
        task_id = params.get("id")
        if task_id is None:
            return False, "Error: Task ID is required for update operation"
        
        # Validate the ID exists
        is_valid, error_msg = validate_task_id_exists(task_id, tasks)
        if not is_valid:
            return False, error_msg
        
        # Validate the new title if provided
        title = params.get("title", "")
        return validate_task_title(title)
    
    elif operation == "delete":
        # For delete operation, validate ID exists
        task_id = params.get("id")
        if task_id is None:
            return False, "Error: Task ID is required for delete operation"
        
        return validate_task_id_exists(task_id, tasks)
    
    elif operation == "toggle":
        # For toggle operation, validate ID exists
        task_id = params.get("id")
        if task_id is None:
            return False, "Error: Task ID is required for toggle operation"
        
        return validate_task_id_exists(task_id, tasks)
    
    else:
        return False, f"Error: Unknown operation '{operation}'"