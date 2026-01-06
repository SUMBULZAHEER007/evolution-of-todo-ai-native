# Data Model: Phase 3 – Controlled Task Updates & Validation

## Task Entity

The validation layer works with the existing Task entity:

```python
class Task:
    id: int          # Unique identifier for the task
    title: str       # Title/description of the task
    completed: bool  # Completion status (True if completed)
    created_at: str  # Creation timestamp in ISO format
```

## Validation Rules

### Task Title Validation
- Must not be empty
- Must not contain only whitespace
- Should be less than 1000 characters (to prevent extremely large titles)

### Task ID Validation
- Must exist in the current task list
- Must be a valid integer
- Must be greater than 0

### Duplicate Title Validation
- New task titles must not match existing titles (if duplicate prevention rule is active)
- Comparison is case-sensitive

## Validation Service Data Flow

### Input Validation Parameters
- `title` (str): Task title to validate
- `task_id` (int): Task ID to validate
- `tasks` (List[Task]): Current list of tasks for reference
- `operation` (str): Type of operation (add, update, delete, toggle)

### Validation Results
- `is_valid` (bool): Whether the validation passed
- `error_message` (str): Descriptive error message if validation failed

## State Transitions

### Task State Transitions
- `pending` → `completed` (via toggle operation)
- `completed` → `pending` (via toggle operation)

### Validation State Transitions
- `unvalidated` → `valid` (if all checks pass)
- `unvalidated` → `invalid` (if any check fails)

## Validation Context

The validation service maintains context about:
- Current list of tasks
- Validation rules configuration
- User confirmation settings