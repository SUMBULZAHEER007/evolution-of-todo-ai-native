# Quickstart Guide: Phase 3 – Controlled Task Updates & Validation

## Overview
This guide provides a quick overview of how to implement and use the validation and confirmation features for the todo application in Phase 3.

## Architecture Overview
- **ValidationService**: Handles all input validation and confirmation prompts
- **main.py**: Orchestrates CLI commands with validation
- **task_manager.py**: Maintains Phase 1 logic (unchanged)
- **persistence_service.py**: Maintains Phase 2 logic (unchanged)

## Implementation Steps

### 1. Create ValidationService Module
Create `src/validation_service.py` with the following functions:
- `validate_task_title(title: str) -> Tuple[bool, str]`
- `validate_task_id_exists(task_id: int, tasks: List[Task]) -> Tuple[bool, str]`
- `validate_duplicate_title(title: str, tasks: List[Task]) -> Tuple[bool, str]`
- `validate_task_operation(operation: str, params: dict, tasks: List[Task]) -> Tuple[bool, str]`
- `get_confirmation(message: str) -> bool`

### 2. Integrate Validation in main.py
Update `main.py` to call validation functions before any operation:
```python
# Before adding a task
is_valid, error_msg = validate_task_title(title)
if not is_valid:
    print(error_msg)
    return

# Before updating/deleting a task
is_valid, error_msg = validate_task_id_exists(task_id, tasks)
if not is_valid:
    print(error_msg)
    return

# Before destructive operations
if not get_confirmation("Are you sure you want to delete this task?"):
    print("Operation cancelled")
    return
```

### 3. Test Validation Logic
- Test invalid task titles (empty, whitespace)
- Test invalid task IDs (non-existent)
- Test confirmation prompts
- Verify Phase 1 & 2 behavior unchanged for valid inputs

## Validation Rules Summary
- Task titles must not be empty or contain only whitespace
- Task IDs must exist in the current task list for update/delete operations
- Confirmation required for delete operations
- Clear, descriptive error messages for all invalid operations
- Phase 1 & 2 functionality preserved for valid inputs

## Error Handling
All validation failures result in error messages following the format: "Error: [descriptive message]"

## Testing Checklist
- [ ] Empty task title rejected with error message
- [ ] Whitespace-only task title rejected with error message
- [ ] Valid task title accepted
- [ ] Non-existent task ID rejected for update with error message
- [ ] Non-existent task ID rejected for delete with error message
- [ ] Confirmation prompt appears for delete operations
- [ ] Delete operation cancelled when user declines confirmation
- [ ] Valid operations proceed normally without validation interference
- [ ] Existing saved tasks load correctly and operations work as expected