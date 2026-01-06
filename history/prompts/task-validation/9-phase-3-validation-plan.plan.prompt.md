---
id: 9
title: phase-3-validation-plan
stage: plan
date: 2026-01-07
surface: agent
model: Qwen
feature: task-validation
branch: 003-task-validation
user: sumbul
command: /sp.plan
labels: [validation, architecture, planning]
links:
  spec: specs/003-task-validation/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/003-task-validation/plan.md
  - specs/003-task-validation/research.md
  - specs/003-task-validation/data-model.md
  - specs/003-task-validation/contracts/validation-service-contract.md
  - specs/003-task-validation/quickstart.md
tests:
  - specs/003-task-validation/plan.md
  - specs/003-task-validation/research.md
---

## Prompt

```
/sp.plan

You are an AI-native Senior Software Architect.

Generate the IMPLEMENTATION PLAN for:

Phase 3 – Controlled Task Updates & Validation

MANDATORY CONTEXT:
- Phase 1: Core CLI todo operations (unchanged)
- Phase 2: Persistent file-based storage (unchanged)
- Phase 3 adds validation + confirmation logic ONLY

REQUIREMENTS:
- No code
- No commands
- No deployment steps
- Preserve Phase 1 & Phase 2 behavior exactly for valid inputs

INCLUDE:
1. High-level architecture for Phase 3
2. Component responsibilities
3. Validation lifecycle flow
4. Confirmation flow for destructive operations
5. Error-handling strategy
6. Phase boundaries & guarantees

CONSTRAINTS:
- task_manager.py MUST remain unchanged
- persistence_service.py MUST remain unchanged
- Validation happens BEFORE any state mutation
- Invalid operations must never reach persistence layer

OUTPUT:
- Clean structured markdown
- Judge-readable
- Deterministic and spec-aligned
```

## Response snapshot

# Implementation Plan: Phase 3 – Controlled Task Updates & Validation

**Branch**: `003-task-validation` | **Date**: 2026-01-07 | **Spec**: [specs/003-task-validation/spec.md](specs/003-task-validation/spec.md)
**Input**: Feature specification from `/specs/003-task-validation/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

This plan outlines the implementation of Phase 3 for the todo application, which adds validation and confirmation logic to all task operations. The implementation will ensure all task operations are validated, deterministic, and preserve Phase 1 & 2 functionality. The core architecture involves a new ValidationService module that handles input validation and confirmation prompts while keeping the existing TaskManager and PersistenceService modules unchanged.

## Technical Context

**Language/Version**: Python 3.11
**Primary Dependencies**: Standard Python libraries (os, json, sys, argparse)
**Storage**: File-based persistence using JSON format
**Testing**: pytest for unit and integration tests
**Target Platform**: Cross-platform CLI application (Windows, macOS, Linux)
**Project Type**: Single CLI application
**Performance Goals**: <50ms response time for all operations
**Constraints**: Must preserve Phase 1 & 2 functionality for valid inputs, no changes to existing modules
**Scale/Scope**: Up to 10,000 tasks in a single file

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

Based on the constitution file, we need to ensure:
1. All changes follow test-first approach (TDD mandatory)
2. New functionality is integrated via CLI interface
3. Text I/O protocol is maintained (stdin/args → stdout, errors → stderr)
4. Integration tests cover new validation contract

## Project Structure

### Documentation (this feature)

```text
specs/003-task-validation/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
src/
├── main.py              # CLI orchestration and error handling
├── task_manager.py      # Phase 1 logic (unchanged)
├── persistence_service.py # Phase 2 logic (unchanged)
└── validation_service.py # Phase 3 validation & confirmation logic

tests/
├── contract/
├── integration/
└── unit/
```

**Structure Decision**: Single project structure selected to maintain simplicity and follow the existing architecture. The new validation_service.py module will handle all validation and confirmation logic while keeping existing modules unchanged.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| New module addition | Required to maintain separation of concerns | Modifying existing modules would break Phase 1 & 2 guarantees |

## Phase 0: Outline & Research

### Unknowns to Research

1. **Validation Layer Integration**: How to integrate validation layer without modifying existing modules
   - Decision: Implement as a service layer that validates before passing to existing modules
   - Rationale: Maintains separation of concerns and preserves existing functionality

2. **Confirmation Prompt Implementation**: Best practices for CLI confirmation prompts
   - Decision: Use standard input with yes/no validation
   - Rationale: Simple, familiar interface for users

3. **Error Message Standards**: Consistent error message format
   - Decision: Standard format "Error: [descriptive message]"
   - Rationale: Clear, distinguishable from regular output

## Phase 1: Design & Contracts

### Data Model for Validation

The validation layer will work with the existing Task entity:

```python
class Task:
    id: int
    title: str
    completed: bool
    created_at: str
```

Validation rules:
- `title` must not be empty or whitespace-only
- `id` must exist in current task list for update/delete operations
- No duplicate titles if duplicate prevention rule is active

### API Contracts

#### ValidationService Interface

```python
def validate_task_title(title: str) -> Tuple[bool, str]:
    """
    Validates task title
    Returns: (is_valid, error_message)
    """

def validate_task_id_exists(task_id: int, tasks: List[Task]) -> Tuple[bool, str]:
    """
    Validates task ID exists in task list
    Returns: (is_valid, error_message)
    """

def validate_duplicate_title(title: str, tasks: List[Task]) -> Tuple[bool, str]:
    """
    Validates task title is not duplicate
    Returns: (is_valid, error_message)
    """

def validate_task_operation(operation: str, params: dict, tasks: List[Task]) -> Tuple[bool, str]:
    """
    Validates a task operation
    Returns: (is_valid, error_message)
    """

def get_confirmation(message: str) -> bool:
    """
    Prompts user for confirmation
    Returns: True if confirmed, False otherwise
    """
```

## Phase 2: Component Responsibilities

### ValidationService
- Handles all input validation logic
- Provides confirmation prompts for destructive operations
- Returns validation results to main.py

### main.py (CLI Orchestration)
- Calls validation service before any operation
- Handles validation failures with appropriate error messages
- Passes valid operations to TaskManager and PersistenceService

### TaskManager (unchanged)
- Maintains Phase 1 functionality
- Receives only validated inputs

### PersistenceService (unchanged)
- Maintains Phase 2 functionality
- Receives only validated operations

## Phase 3: Validation Lifecycle Flow

1. User enters command (add, update, delete, toggle)
2. main.py receives command
3. main.py calls ValidationService to validate inputs
4. If validation passes:
   - main.py calls TaskManager + PersistenceService
   - Operation completes normally
5. If validation fails:
   - Error message displayed to user
   - Operation terminates without state mutation

## Phase 4: Confirmation Flow for Destructive Operations

1. User initiates destructive operation (update, delete)
2. ValidationService validates inputs
3. ValidationService prompts for confirmation
4. If user confirms:
   - Operation proceeds to TaskManager + PersistenceService
5. If user declines:
   - Operation cancelled with appropriate message

## Phase 5: Error-Handling Strategy

- All validation failures result in descriptive error messages
- Error messages follow format: "Error: [descriptive message]"
- No state mutation occurs for invalid operations
- Existing functionality preserved for valid inputs
- Graceful handling of edge cases (empty task list, etc.)

## Phase Boundaries & Guarantees

### Phase 1 & 2 Preservation Guarantees
- task_manager.py remains completely unchanged
- persistence_service.py remains completely unchanged
- Valid inputs follow the exact same code path as before
- All existing functionality preserved for valid inputs

### Phase 3 Validation Guarantees
- All validation occurs before any state mutation
- Invalid operations never reach persistence layer
- Clear, descriptive error messages for all failure cases
- Confirmation required for destructive operations