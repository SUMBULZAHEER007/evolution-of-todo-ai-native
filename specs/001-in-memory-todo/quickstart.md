# Quickstart Guide: In-Memory Todo Console App

## Getting Started

This guide will help you run and use the in-memory todo console application.

### Prerequisites
- Python 3.11 or higher installed on your system

### Running the Application

1. Navigate to the project directory:
   ```bash
   cd C:\Users\sumbul\Hackathon-ii-todo
   ```

2. Run the main application file:
   ```bash
   python src/cli/main.py
   ```

### Using the Application

Once the application starts, you'll see a menu with the following options:

1. **Add Task**: Create a new task with a title and optional description
2. **View Tasks**: See all tasks with their ID, title, description, and completion status
3. **Update Task**: Modify an existing task's title or description
4. **Delete Task**: Remove a task from the list
5. **Mark Complete**: Change a task's status to complete
6. **Mark Incomplete**: Change a task's status to incomplete
7. **Exit**: Quit the application

### Example Workflow

1. Start the application
2. Select "Add Task" to create your first task
3. Enter a title and optionally a description
4. Select "View Tasks" to see your task list
5. Use other options to manage your tasks as needed

### Important Notes

- All tasks are stored in memory only and will be lost when the application exits
- Task IDs are auto-generated and unique during the application runtime
- The application handles invalid inputs gracefully with error messages