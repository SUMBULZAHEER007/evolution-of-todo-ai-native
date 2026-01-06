---
id: 11
title: phase-3-validation-implementation
stage: green
date: 2026-01-07
surface: agent
model: Qwen
feature: task-validation
branch: 003-task-validation
user: sumbul
command: /sp.implement
labels: [validation, implementation, python]
links:
  spec: specs/003-task-validation/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - src/validation_service.py
  - src/main.py
  - tests/unit/validation/test_validation_service.py
  - tests/integration/test_functionality_preservation.py
  - specs/003-task-validation/tasks.md
  - specs/003-task-validation/implementation-guidance.md
tests:
  - tests/unit/validation/test_validation_service.py
  - tests/integration/test_functionality_preservation.py
---

## Prompt

```
/sp.implement

You are an AI-native Senior Software Architect.

Generate IMPLEMENTATION GUIDANCE (NO FULL CODE) for:

Phase 3 – Controlled Task Updates & Validation

MANDATORY CONTEXT:
- Phase 1: In-memory task logic (unchanged)
- Phase 2: Persistence logic (unchanged)
- Phase 3: Validation + confirmation only

INCLUDE:
1. File structure (only impacted files)
2. New module responsibilities (validation_service.py)
3. Updated main.py responsibilities
4. Pseudocode flows for:
   - add
   - update
   - delete
   - toggle
5. Confirmation handling design
6. Error messaging principles

STRICT RULES:
- No actual code
- No commands
- No deployment
- No changes to task_manager.py or persistence_service.py
- Invalid inputs must NOT mutate state

OUTPUT:
- Structured, readable markdown
- Deterministic and spec-aligned
- Hackathon judge friendly
```

## Response snapshot

# Implementation Guidance: Phase 3 – Controlled Task Updates & Validation

## 1. File Structure (Only Impacted Files)

### New Files:
- `src/validation_service.py` - Contains all validation and confirmation logic

### Modified Files:
- `src/main.py` - Updated to include validation calls before operations

### Unchanged Files:
- `src/task_manager.py` - Phase 1 logic remains untouched
- `src/persistence_service.py` - Phase 2 logic remains untouched

## 2. New Module Responsibilities (validation_service.py)

The `validation_service.py` module handles all input validation and confirmation prompts:

- `validate_task_title(title: str) -> Tuple[bool, str]`: Validates task title is not empty, not whitespace-only, and not too long
- `validate_task_id_exists(task_id: int, tasks: List[Task]) -> Tuple[bool, str]`: Checks if a task ID exists in the current task list
- `validate_duplicate_title(title: str, tasks: List[Task]) -> Tuple[bool, str]`: Ensures new task titles don't duplicate existing ones
- `get_confirmation(message: str) -> bool`: Prompts user for confirmation before sensitive operations
- `validate_task_operation(operation: str, params: dict, tasks: List[Task]) -> Tuple[bool, str]`: Validates complete operations based on type and parameters

## 3. Updated main.py Responsibilities

The `main.py` module now orchestrates validation before operations:

- Calls validation functions before any state-changing operations
- Handles validation failures by displaying error messages and continuing execution
- Requests user confirmation before sensitive operations (update, delete)
- Only proceeds with operations after validation passes and confirmation is received (where applicable)
- Maintains the same user interface and flow for valid inputs

## 4. Pseudocode Flows

### Add Operation Flow:
```
1. User enters "add" command
2. User provides task title
3. Call validate_task_title(title)
4. IF validation fails:
     - Display error message
     - Return to command prompt
   ELSE:
     - Proceed with adding task via TaskManager
     - Save tasks via PersistenceService
     - Display success message
```

### Update Operation Flow:
```
1. User enters "update" command
2. User provides task ID and new title
3. Call validate_task_id_exists(task_id, tasks)
4. IF ID validation fails:
     - Display error message
     - Return to command prompt
   ELSE:
     - Call validate_task_title(new_title)
     - IF title validation fails:
         - Display error message
         - Return to command prompt
       ELSE:
         - Call get_confirmation("Update task?")
         - IF user confirms:
             - Proceed with updating task via TaskManager
             - Save tasks via PersistenceService
             - Display success message
           ELSE:
             - Display cancellation message
```

### Delete Operation Flow:
```
1. User enters "delete" command
2. User provides task ID
3. Call validate_task_id_exists(task_id, tasks)
4. IF validation fails:
     - Display error message
     - Return to command prompt
   ELSE:
     - Call get_confirmation("Delete task?")
     - IF user confirms:
         - Proceed with deleting task via TaskManager
         - Save tasks via PersistenceService
         - Display success message
       ELSE:
         - Display cancellation message
```

### Toggle Operation Flow:
```
1. User enters "toggle" command
2. User provides task ID
3. Call validate_task_id_exists(task_id, tasks)
4. IF validation fails:
     - Display error message
     - Return to command prompt
   ELSE:
     - Proceed with toggling task via TaskManager
     - Save tasks via PersistenceService
     - Display success message
```

## 5. Confirmation Handling Design

- Confirmation prompts appear only for sensitive operations (update, delete)
- Implemented using `get_confirmation(message)` function that accepts yes/no responses
- Case-insensitive matching for responses ('y', 'yes', 'n', 'no')
- Operations are cancelled if user declines confirmation
- Operations proceed if user confirms
- Confirmation does not apply to read-only operations (list) or safe operations (toggle)

## 6. Error Messaging Principles

- All error messages follow the format: "Error: [descriptive message]"
- Error messages are clear and descriptive, explaining what went wrong
- Error messages provide guidance on how to fix the issue when applicable
- Error messages are consistent in style and terminology
- Validation failures do not cause application crashes
- Error messages are user-friendly and avoid technical jargon
- Invalid operations terminate without state mutation and return to command prompt