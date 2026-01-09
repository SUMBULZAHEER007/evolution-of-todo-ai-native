#!/usr/bin/env python3
"""
Todo CLI Application - In-Memory Implementation

A command-line interface for managing todo tasks in memory.
Features include: Add, List, Update, Delete, and Mark Complete.
"""

import sys
import os
from typing import Optional

# Add the src directory to the path to import modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from todo_manager import TodoManager


def display_menu():
    """Display the main menu options."""
    print("\n--- Todo CLI App ---")
    print("1. Add Task")
    print("2. List Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Toggle Task Status")
    print("6. Exit")
    print("--------------------")


def get_user_input(prompt: str) -> str:
    """
    Get input from the user with a given prompt.

    Args:
        prompt: The prompt to display to the user

    Returns:
        The user's input as a string
    """
    try:
        return input(prompt).strip()
    except (EOFError, KeyboardInterrupt):
        print("\n\nExiting application...")
        sys.exit(0)


def get_task_id_input(manager: TodoManager) -> Optional[int]:
    """
    Get a valid task ID from user input.

    Args:
        manager: The TodoManager instance to validate against

    Returns:
        The task ID if valid, None otherwise
    """
    task_id_str = get_user_input("Enter task ID: ")

    try:
        task_id = int(task_id_str)
        # Validate that the task exists
        if manager.get_task_by_id(task_id) is None:
            print(f"Error: Task with ID {task_id} does not exist.")
            return None
        return task_id
    except ValueError:
        print("Error: Please enter a valid number for the task ID.")
        return None


def add_task(manager: TodoManager):
    """Handle adding a new task."""
    title = get_user_input("Enter task title: ")

    if not title:
        print("Error: Task title cannot be empty.")
        return

    description = get_user_input("Enter task description (optional, press Enter to skip): ")
    description = description if description else None

    task = manager.add_task(title, description)
    print(f"Added task: {task}")


def list_tasks(manager: TodoManager):
    """Handle listing all tasks."""
    tasks = manager.get_tasks()

    if not tasks:
        print("No tasks found.")
        return

    print("\nYour Tasks:")
    for task in tasks:
        status = "Completed" if task.completed else "Pending"
        print(f"  {task} - {status}")
        if task.description:
            print(f"    Description: {task.description}")


def update_task(manager: TodoManager):
    """Handle updating an existing task."""
    task_id = get_task_id_input(manager)
    if task_id is None:
        return

    task = manager.get_task_by_id(task_id)
    if task is None:
        print(f"Task with ID {task_id} not found.")
        return

    print(f"Current title: {task.title}")
    new_title = get_user_input("Enter new title (press Enter to keep current): ")
    new_title = new_title if new_title else None

    print(f"Current description: {task.description or 'None'}")
    new_description = get_user_input("Enter new description (press Enter to keep current): ")
    new_description = new_description if new_description != '' else None

    updated_task = manager.update_task(task_id, new_title, new_description)
    if updated_task:
        print(f"Updated task: {updated_task}")
    else:
        print(f"Failed to update task with ID {task_id}.")


def delete_task(manager: TodoManager):
    """Handle deleting a task."""
    task_id = get_task_id_input(manager)
    if task_id is None:
        return

    task = manager.get_task_by_id(task_id)
    if task is None:
        print(f"Task with ID {task_id} not found.")
        return

    confirm = get_user_input(f"Are you sure you want to delete task '{task.title}'? (y/N): ")
    if confirm.lower() in ['y', 'yes']:
        deleted_task = manager.delete_task(task_id)
        if deleted_task:
            print(f"Deleted task: {deleted_task}")
        else:
            print(f"Failed to delete task with ID {task_id}.")
    else:
        print("Deletion cancelled.")


def toggle_task_status(manager: TodoManager):
    """Handle toggling a task's completion status."""
    task_id = get_task_id_input(manager)
    if task_id is None:
        return

    task = manager.toggle_task_status(task_id)
    if task:
        status = "completed" if task.completed else "pending"
        print(f"Toggled task status: {task} - Now {status}")
    else:
        print(f"Failed to toggle task with ID {task_id}.")


def main():
    """Main application loop."""
    print("Welcome to the Todo CLI App!")
    print("This is an in-memory implementation - tasks will be lost when the app exits.")

    manager = TodoManager()

    while True:
        display_menu()
        choice = get_user_input("Select an option (1-6): ")

        if choice == "1":
            add_task(manager)
        elif choice == "2":
            list_tasks(manager)
        elif choice == "3":
            update_task(manager)
        elif choice == "4":
            delete_task(manager)
        elif choice == "5":
            toggle_task_status(manager)
        elif choice == "6":
            print("Goodbye!")
            sys.exit(0)
        else:
            print("Invalid option. Please select 1-6.")


if __name__ == "__main__":
    main()