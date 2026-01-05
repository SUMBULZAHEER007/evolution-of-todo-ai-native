# Phase 1 Specification – In-Memory Todo Console App

## User Stories
1. As a user, I can add a task with a title and optional description.
2. As a user, I can view all tasks with their completion status.
3. As a user, I can update a task’s title or description.
4. As a user, I can delete a task.
5. As a user, I can mark a task as complete or incomplete.

## Functional Requirements
- Each task shall have a unique identifier.
- Tasks shall be stored in memory for the duration of the program.
- The system shall allow adding a task with title and optional description.
- The system shall list all existing tasks with status.
- The system shall allow updating an existing task by ID.
- The system shall allow deleting a task by ID.
- The system shall allow toggling completion status.
- The system shall handle invalid task IDs gracefully.
- The system shall handle empty task lists without error.

## Acceptance Criteria
- When a task is added, it appears in the task list.
- When tasks are listed, their ID, title, and status are visible.
- Updating a task reflects immediately in subsequent views.
- Deleting a task permanently removes it from the list.
- Toggling completion updates the task status correctly.
- Invalid inputs do not crash the application.

## Edge Cases
- Attempting to update or delete a non-existent task.
- Listing tasks when no tasks exist.
- Providing invalid input types (e.g., non-numeric IDs).
