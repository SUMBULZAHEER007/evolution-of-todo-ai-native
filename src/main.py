import os
import sys
from task_manager import TaskManager
from persistence_service import PersistenceService

def main():
    # Initialize persistence service
    persistence_service = PersistenceService('data/todos.json')
    
    # Load tasks from file or initialize empty list
    tasks = persistence_service.load_tasks()
    
    # Initialize task manager with loaded tasks
    task_manager = TaskManager(tasks)
    
    print("Welcome to the Todo CLI App!")
    print("Commands: add, list, update, delete, toggle, exit")
    
    while True:
        try:
            command = input("\nEnter command: ").strip().lower()
            
            if command == 'add':
                title = input("Enter task title: ").strip()
                if title:
                    task = task_manager.add_task(title)
                    persistence_service.save_tasks(task_manager.get_tasks())
                    print(f"Added task: {task['id']}: {task['title']}")
                else:
                    print("Task title cannot be empty.")
            
            elif command == 'list':
                tasks = task_manager.get_tasks()
                if not tasks:
                    print("No tasks found.")
                else:
                    for task in tasks:
                        status = "✓" if task['completed'] else "○"
                        print(f"{status} {task['id']}: {task['title']} (Created: {task['created_at']})")
            
            elif command == 'update':
                try:
                    task_id = int(input("Enter task ID to update: "))
                    new_title = input("Enter new title: ").strip()
                    if new_title:
                        updated_task = task_manager.update_task(task_id, new_title)
                        if updated_task:
                            persistence_service.save_tasks(task_manager.get_tasks())
                            print(f"Updated task: {updated_task['id']}: {updated_task['title']}")
                        else:
                            print(f"Task with ID {task_id} not found.")
                    else:
                        print("Task title cannot be empty.")
                except ValueError:
                    print("Invalid task ID. Please enter a number.")
            
            elif command == 'delete':
                try:
                    task_id = int(input("Enter task ID to delete: "))
                    deleted_task = task_manager.delete_task(task_id)
                    if deleted_task:
                        persistence_service.save_tasks(task_manager.get_tasks())
                        print(f"Deleted task: {deleted_task['id']}: {deleted_task['title']}")
                    else:
                        print(f"Task with ID {task_id} not found.")
                except ValueError:
                    print("Invalid task ID. Please enter a number.")
            
            elif command == 'toggle':
                try:
                    task_id = int(input("Enter task ID to toggle: "))
                    toggled_task = task_manager.toggle_task(task_id)
                    if toggled_task:
                        persistence_service.save_tasks(task_manager.get_tasks())
                        status = "completed" if toggled_task['completed'] else "pending"
                        print(f"Toggled task: {toggled_task['id']}: {toggled_task['title']} ({status})")
                    else:
                        print(f"Task with ID {task_id} not found.")
                except ValueError:
                    print("Invalid task ID. Please enter a number.")
            
            elif command == 'exit':
                print("Goodbye!")
                sys.exit(0)
            
            else:
                print("Unknown command. Available commands: add, list, update, delete, toggle, exit")
        
        except KeyboardInterrupt:
            print("\nGoodbye!")
            sys.exit(0)
        except Exception as e:
            print(f"An error occurred: {str(e)}")

if __name__ == "__main__":
    # Ensure data directory exists
    os.makedirs('data', exist_ok=True)
    main()