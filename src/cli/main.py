#!/usr/bin/env python3
"""
Main entry point for the In-Memory Todo Console Application.

This application allows users to:
- Add tasks with title and optional description
- View all tasks with their completion status
- Update task details
- Delete tasks
- Mark tasks as complete/incomplete
"""

from ..services.task_service import TaskService
from ..lib.utils import validate_task_title, validate_task_id, format_task_display


def display_menu():
    """Display the main menu options."""
    print("\n" + "="*50)
    print("           IN-MEMORY TODO CONSOLE APP")
    print("="*50)
    print("1. Add Task")
    print("2. View All Tasks")
    print("3. Mark Task Complete")
    print("4. Mark Task Incomplete")
    print("5. Update Task")
    print("6. Delete Task")
    print("7. Exit")
    print("-"*50)


def get_user_choice():
    """Get and validate user's menu choice."""
    while True:
        try:
            choice = input("Select an option (1-7): ").strip()
            if choice in ['1', '2', '3', '4', '5', '6', '7']:
                return int(choice)
            else:
                print("Invalid choice. Please enter a number between 1 and 7.")
        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            exit(0)
        except EOFError:
            print("\n\nGoodbye!")
            exit(0)


def add_task_cli(task_service):
    """Handle adding a new task via CLI."""
    print("\n--- Add New Task ---")

    # Get task title
    while True:
        title = input("Enter task title: ").strip()
        if validate_task_title(title):
            break
        else:
            print("Task title cannot be empty. Please enter a valid title.")

    # Get optional task description
    description_input = input("Enter task description (optional, press Enter to skip): ").strip()
    description = description_input if description_input else None

    # Add the task
    try:
        new_task = task_service.add_task(title, description)
        print(f"✓ Task added successfully! ID: {new_task.id}, Title: {new_task.title}")
    except ValueError as e:
        print(f"✗ Error adding task: {e}")


def view_tasks_cli(task_service):
    """Handle viewing all tasks via CLI."""
    print("\n--- All Tasks ---")

    tasks = task_service.get_all_tasks()

    if not tasks:
        print("No tasks found. Your task list is empty.")
        return

    for task in tasks:
        status = "✓" if task.completed else "○"
        desc = f"\n     Description: {task.description}" if task.description else ""
        print(f"[{status}] ID: {task.id} | Title: {task.title}{desc}")


def mark_task_complete_cli(task_service):
    """Handle marking a task as complete via CLI."""
    print("\n--- Mark Task Complete ---")

    if not task_service.get_all_tasks():
        print("No tasks available. Add some tasks first.")
        return

    try:
        task_id_input = input("Enter the task ID to mark as complete: ").strip()

        if not validate_task_id(task_id_input):
            print("Invalid task ID. Please enter a positive integer.")
            return

        task_id = int(task_id_input)

        if task_service.mark_task_complete(task_id):
            print(f"✓ Task {task_id} marked as complete successfully!")
        else:
            print(f"✗ Task with ID {task_id} not found.")
    except ValueError:
        print("Invalid input. Please enter a valid task ID.")


def mark_task_incomplete_cli(task_service):
    """Handle marking a task as incomplete via CLI."""
    print("\n--- Mark Task Incomplete ---")

    if not task_service.get_all_tasks():
        print("No tasks available. Add some tasks first.")
        return

    try:
        task_id_input = input("Enter the task ID to mark as incomplete: ").strip()

        if not validate_task_id(task_id_input):
            print("Invalid task ID. Please enter a positive integer.")
            return

        task_id = int(task_id_input)

        if task_service.mark_task_incomplete(task_id):
            print(f"✓ Task {task_id} marked as incomplete successfully!")
        else:
            print(f"✗ Task with ID {task_id} not found.")
    except ValueError:
        print("Invalid input. Please enter a valid task ID.")


def update_task_cli(task_service):
    """Handle updating a task via CLI."""
    print("\n--- Update Task ---")

    if not task_service.get_all_tasks():
        print("No tasks available. Add some tasks first.")
        return

    try:
        task_id_input = input("Enter the task ID to update: ").strip()

        if not validate_task_id(task_id_input):
            print("Invalid task ID. Please enter a positive integer.")
            return

        task_id = int(task_id_input)

        # Check if task exists
        task = task_service.get_task_by_id(task_id)
        if not task:
            print(f"✗ Task with ID {task_id} not found.")
            return

        print(f"Current task: {task.title}")
        if task.description:
            print(f"Current description: {task.description}")

        # Get new title if user wants to update it
        new_title_input = input("Enter new title (or press Enter to keep current): ").strip()
        new_title = new_title_input if new_title_input else None

        # Validate new title if provided
        if new_title and not validate_task_title(new_title):
            print("Invalid title. Title cannot be empty.")
            return

        # Get new description if user wants to update it
        new_description_input = input("Enter new description (or press Enter to keep current): ").strip()
        new_description = new_description_input if new_description_input != "" else None

        # Update the task
        if task_service.update_task(task_id, new_title, new_description):
            print(f"✓ Task {task_id} updated successfully!")
        else:
            print(f"✗ Failed to update task with ID {task_id}.")
    except ValueError:
        print("Invalid input. Please enter a valid task ID.")


def delete_task_cli(task_service):
    """Handle deleting a task via CLI."""
    print("\n--- Delete Task ---")

    if not task_service.get_all_tasks():
        print("No tasks available. Add some tasks first.")
        return

    try:
        task_id_input = input("Enter the task ID to delete: ").strip()

        if not validate_task_id(task_id_input):
            print("Invalid task ID. Please enter a positive integer.")
            return

        task_id = int(task_id_input)

        # Check if task exists
        task = task_service.get_task_by_id(task_id)
        if not task:
            print(f"✗ Task with ID {task_id} not found.")
            return

        print(f"Task to delete: {task.title}")
        if task.description:
            print(f"Description: {task.description}")

        # Confirm deletion
        confirm = input(f"Are you sure you want to delete task {task_id}? (y/n): ").strip().lower()
        if confirm not in ['y', 'yes']:
            print("Task deletion cancelled.")
            return

        # Delete the task
        if task_service.delete_task(task_id):
            print(f"✓ Task {task_id} deleted successfully!")
        else:
            print(f"✗ Failed to delete task with ID {task_id}.")
    except ValueError:
        print("Invalid input. Please enter a valid task ID.")


def main():
    """Main application loop."""
    print("Welcome to the In-Memory Todo Console App!")

    # Initialize the task service
    task_service = TaskService()

    # Main application loop
    while True:
        display_menu()
        choice = get_user_choice()

        if choice == 1:
            add_task_cli(task_service)
        elif choice == 2:
            view_tasks_cli(task_service)
        elif choice == 3:
            mark_task_complete_cli(task_service)
        elif choice == 4:
            mark_task_incomplete_cli(task_service)
        elif choice == 5:
            update_task_cli(task_service)
        elif choice == 6:
            delete_task_cli(task_service)
        elif choice == 7:
            print("Thank you for using the In-Memory Todo Console App!")
            break


if __name__ == "__main__":
    main()