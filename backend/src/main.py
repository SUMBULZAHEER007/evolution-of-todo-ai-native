"""
Phase 1: In-Memory CLI Todo Application with Python 3.13

This is the main CLI application entry point for the in-memory todo system.
"""

import sys
from typing import Optional
from .todo_manager import TodoManager
from .models.todo import Todo


def display_menu():
    """Display the main menu options."""
    print("\n=== Todo CLI Application ===")
    print("1. Add Todo")
    print("2. List Todos")
    print("3. Update Todo")
    print("4. Delete Todo")
    print("5. Mark Todo Complete")
    print("6. Exit")
    print("=============================")


def get_user_choice() -> str:
    """Get and validate user's menu choice."""
    while True:
        choice = input("Enter your choice (1-6): ").strip()
        if choice in ['1', '2', '3', '4', '5', '6']:
            return choice
        print("Invalid choice. Please enter a number between 1 and 6.")


def add_todo_cli(manager: TodoManager):
    """Handle adding a new todo via CLI."""
    print("\n--- Add New Todo ---")
    title = input("Enter todo title: ").strip()
    if not title:
        print("Title cannot be empty.")
        return
    
    description = input("Enter description (optional, press Enter to skip): ").strip()
    description = description if description else None
    
    todo = manager.add_todo(title, description)
    print(f"Added todo with ID: {todo.id}")


def list_todos_cli(manager: TodoManager):
    """Display all todos via CLI."""
    print("\n--- All Todos ---")
    todos = manager.list_todos()
    
    if not todos:
        print("No todos found.")
        return
    
    for todo in todos:
        status = "✓" if todo.is_completed else "○"
        print(f"[{status}] ID: {todo.id} | Title: {todo.title}")
        if todo.description:
            print(f"    Description: {todo.description}")
        print(f"    Created: {todo.created_at.strftime('%Y-%m-%d %H:%M:%S')}")
        print()


def get_todo_id() -> Optional[int]:
    """Get and validate a todo ID from user input."""
    try:
        todo_id_str = input("Enter todo ID: ").strip()
        return int(todo_id_str)
    except ValueError:
        print("Invalid ID. Please enter a number.")
        return None


def update_todo_cli(manager: TodoManager):
    """Handle updating a todo via CLI."""
    print("\n--- Update Todo ---")
    todo_id = get_todo_id()
    if todo_id is None:
        return
    
    todo = manager.get_todo(todo_id)
    if not todo:
        print(f"No todo found with ID: {todo_id}")
        return
    
    print(f"Current todo: {todo.title}")
    if todo.description:
        print(f"Current description: {todo.description}")
    
    new_title = input(f"Enter new title (press Enter to keep '{todo.title}'): ").strip()
    new_title = new_title if new_title else None
    
    new_description = input(f"Enter new description (press Enter to keep current): ").strip()
    new_description = new_description if new_description != "" else None
    
    updated_todo = manager.update_todo(todo_id, new_title, new_description)
    if updated_todo:
        print(f"Todo updated successfully!")
    else:
        print("Failed to update todo.")


def delete_todo_cli(manager: TodoManager):
    """Handle deleting a todo via CLI."""
    print("\n--- Delete Todo ---")
    todo_id = get_todo_id()
    if todo_id is None:
        return
    
    success = manager.delete_todo(todo_id)
    if success:
        print(f"Todo with ID {todo_id} deleted successfully.")
    else:
        print(f"No todo found with ID: {todo_id}")


def mark_complete_cli(manager: TodoManager):
    """Handle marking a todo as complete via CLI."""
    print("\n--- Mark Todo Complete ---")
    todo_id = get_todo_id()
    if todo_id is None:
        return
    
    success = manager.mark_complete(todo_id)
    if success:
        print(f"Todo with ID {todo_id} marked as complete.")
    else:
        print(f"No todo found with ID: {todo_id}")


def main():
    """Main function for the CLI application."""
    print("Starting Todo CLI Application (Phase 1)")
    print("Using in-memory storage with Python 3.13+ features")
    
    manager = TodoManager()
    
    while True:
        display_menu()
        choice = get_user_choice()
        
        if choice == '1':
            add_todo_cli(manager)
        elif choice == '2':
            list_todos_cli(manager)
        elif choice == '3':
            update_todo_cli(manager)
        elif choice == '4':
            delete_todo_cli(manager)
        elif choice == '5':
            mark_complete_cli(manager)
        elif choice == '6':
            print("Goodbye!")
            sys.exit(0)


if __name__ == "__main__":
    main()