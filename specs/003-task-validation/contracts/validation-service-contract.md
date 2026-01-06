# API Contract: Validation Service

## Overview
The ValidationService provides validation and confirmation functionality for the todo application. It ensures all operations are validated before reaching the persistence layer.

## Interface Definition

### validate_task_title(title: str) -> Tuple[bool, str]
Validates a task title according to business rules.

**Parameters:**
- `title` (str): The task title to validate

**Returns:**
- `Tuple[bool, str]`: (is_valid, error_message)
  - `is_valid`: True if title is valid, False otherwise
  - `error_message`: Descriptive message if validation fails, empty string if valid

**Validation Rules:**
- Title must not be empty
- Title must not contain only whitespace
- Title should be less than 1000 characters

**Example:**
```python
is_valid, error_msg = validate_task_title("Buy groceries")
# Returns: (True, "") for valid title
# Returns: (False, "Error: Task title cannot be empty") for invalid title
```

### validate_task_id_exists(task_id: int, tasks: List[Task]) -> Tuple[bool, str]
Validates that a task ID exists in the current task list.

**Parameters:**
- `task_id` (int): The task ID to validate
- `tasks` (List[Task]): Current list of tasks to check against

**Returns:**
- `Tuple[bool, str]`: (is_valid, error_message)
  - `is_valid`: True if ID exists, False otherwise
  - `error_message`: Descriptive message if validation fails, empty string if valid

**Validation Rules:**
- Task ID must exist in the current task list
- Task ID must be a positive integer

**Example:**
```python
tasks = [Task(1, "Task 1", False), Task(2, "Task 2", True)]
is_valid, error_msg = validate_task_id_exists(1, tasks)
# Returns: (True, "") if ID exists
# Returns: (False, "Error: Task with ID 5 does not exist") if ID doesn't exist
```

### validate_duplicate_title(title: str, tasks: List[Task]) -> Tuple[bool, str]
Validates that a task title is not a duplicate of existing titles.

**Parameters:**
- `title` (str): The task title to validate
- `tasks` (List[Task]): Current list of tasks to check against

**Returns:**
- `Tuple[bool, str]`: (is_valid, error_message)
  - `is_valid`: True if title is not duplicate, False otherwise
  - `error_message`: Descriptive message if validation fails, empty string if valid

**Validation Rules:**
- Title must not match any existing task title (case-sensitive)

**Example:**
```python
tasks = [Task(1, "Task 1", False), Task(2, "Task 2", True)]
is_valid, error_msg = validate_duplicate_title("New Task", tasks)
# Returns: (True, "") if title is not duplicate
# Returns: (False, "Error: Task with title 'Task 1' already exists") if duplicate
```

### validate_task_operation(operation: str, params: dict, tasks: List[Task]) -> Tuple[bool, str]
Validates a complete task operation based on operation type and parameters.

**Parameters:**
- `operation` (str): The type of operation ("add", "update", "delete", "toggle")
- `params` (dict): Parameters for the operation
- `tasks` (List[Task]): Current list of tasks to validate against

**Returns:**
- `Tuple[bool, str]`: (is_valid, error_message)
  - `is_valid`: True if operation is valid, False otherwise
  - `error_message`: Descriptive message if validation fails, empty string if valid

**Validation Rules:**
- For "add": validate title
- For "update": validate ID exists and new title
- For "delete": validate ID exists
- For "toggle": validate ID exists

**Example:**
```python
params = {"id": 1, "title": "Updated task"}
is_valid, error_msg = validate_task_operation("update", params, tasks)
# Returns: (True, "") if operation is valid
# Returns: (False, "Error: Task with ID 1 does not exist") if ID doesn't exist
```

### get_confirmation(message: str) -> bool
Prompts the user for confirmation before executing a potentially destructive operation.

**Parameters:**
- `message` (str): The confirmation message to display

**Returns:**
- `bool`: True if user confirms, False if user declines

**Behavior:**
- Displays the confirmation message to the user
- Waits for user input (y/yes or n/no)
- Returns True for affirmative responses, False for negative responses
- Case-insensitive matching for responses

**Example:**
```python
confirmed = get_confirmation("Are you sure you want to delete this task?")
# Returns: True if user confirms
# Returns: False if user declines
```

## Error Handling Contract

All validation functions return a tuple with a boolean indicating validity and an error message string. When validation fails, the error message should be:
- Clear and descriptive
- Start with "Error: "
- Explain what went wrong and how to fix it (when applicable)

## Integration Contract

The ValidationService is designed to be used in the following workflow:
1. main.py receives a command from the user
2. main.py calls the appropriate validation function(s) from ValidationService
3. If validation passes (is_valid=True), main.py proceeds with the operation using TaskManager and PersistenceService
4. If validation fails (is_valid=False), main.py displays the error message to the user and terminates the operation
5. For destructive operations, main.py calls get_confirmation() and only proceeds if the user confirms