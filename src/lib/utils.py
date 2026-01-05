"""
Utility functions for the In-Memory Todo Console Application.

This module contains helper functions for input validation and other utilities.
"""

from typing import Union


def validate_task_title(title: str) -> bool:
    """
    Validate that a task title is not empty or only whitespace.
    
    Args:
        title (str): The title to validate
        
    Returns:
        bool: True if the title is valid, False otherwise
    """
    if not isinstance(title, str):
        return False
    
    return bool(title.strip())


def validate_task_id(task_id: Union[str, int]) -> bool:
    """
    Validate that a task ID is a positive integer.

    Args:
        task_id (Union[str, int]): The task ID to validate

    Returns:
        bool: True if the task ID is valid, False otherwise
    """
    if isinstance(task_id, str):
        # Check if the string is empty or contains non-numeric characters
        if not task_id or not task_id.strip().lstrip('-+').isdigit():
            return False
        try:
            task_id = int(task_id)
        except ValueError:
            return False

    return isinstance(task_id, int) and task_id > 0


def handle_non_numeric_input(input_str: str) -> Union[int, None]:
    """
    Handle non-numeric input gracefully by attempting to convert to int.

    Args:
        input_str (str): The input string to convert

    Returns:
        Union[int, None]: The integer value if conversion is successful, None otherwise
    """
    if not input_str or not input_str.strip().lstrip('-+').isdigit():
        return None

    try:
        return int(input_str)
    except ValueError:
        return None


def validate_non_negative_number(value: Union[str, int, float]) -> bool:
    """
    Validate that a value is a non-negative number.
    
    Args:
        value (Union[str, int, float]): The value to validate
        
    Returns:
        bool: True if the value is valid, False otherwise
    """
    if isinstance(value, str):
        try:
            value = float(value)
        except ValueError:
            return False
    
    return isinstance(value, (int, float)) and value >= 0


def format_task_display(task) -> str:
    """
    Format a task for display in the CLI.
    
    Args:
        task: The task object to format
        
    Returns:
        str: Formatted string representation of the task
    """
    status = "✓" if task.completed else "○"
    desc = f"\n     Description: {task.description}" if task.description else ""
    return f"[{status}] ID: {task.id} | Title: {task.title}{desc}"


def get_user_confirmation(prompt: str) -> bool:
    """
    Get yes/no confirmation from the user.
    
    Args:
        prompt (str): The confirmation prompt to display
        
    Returns:
        bool: True if user confirms, False otherwise
    """
    while True:
        response = input(f"{prompt} (y/n): ").strip().lower()
        if response in ['y', 'yes']:
            return True
        elif response in ['n', 'no']:
            return False
        else:
            print("Please enter 'y' for yes or 'n' for no.")