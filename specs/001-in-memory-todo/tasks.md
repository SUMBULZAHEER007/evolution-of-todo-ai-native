---

description: "Task list for in-memory todo console app implementation"
---

# Tasks: In-Memory Todo Console App

**Input**: Design documents from `/specs/001-in-memory-todo/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, quickstart.md

**Tests**: The feature specification does not explicitly request tests, so test tasks are not included.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure per implementation plan in src/
- [x] T002 [P] Create src/models/ directory
- [x] T003 [P] Create src/services/ directory
- [x] T004 [P] Create src/cli/ directory
- [x] T005 [P] Create src/lib/ directory
- [x] T006 [P] Create tests/unit/ directory
- [x] T007 [P] Create tests/integration/ directory
- [x] T008 Create src/cli/main.py entry point file

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T009 Create Task model in src/models/task.py
- [x] T010 Create TaskList model in src/models/task_list.py
- [x] T011 Create TaskService in src/services/task_service.py
- [x] T012 Create utility functions in src/lib/utils.py
- [x] T013 Implement basic CLI menu structure in src/cli/main.py
- [x] T014 Implement input validation functions in src/lib/utils.py
- [x] T015 Set up in-memory storage in TaskList model
- [x] T016 Implement unique ID generation for tasks

---

## Phase 3: User Story 1 - Add New Task (Priority: P1) 🎯 MVP

**Goal**: Enable users to add a task with a title and optional description to keep track of things they need to do

**Independent Test**: Can be fully tested by adding a task through the CLI and verifying it appears in the task list with a unique ID and correct status. This delivers the basic value of capturing tasks.

### Implementation for User Story 1

- [x] T017 [P] [US1] Implement Task constructor with validation in src/models/task.py
- [x] T018 [US1] Implement add_task method in TaskService in src/services/task_service.py
- [x] T019 [US1] Add 'Add Task' option to CLI menu in src/cli/main.py
- [x] T020 [US1] Implement add task functionality in CLI with user prompts in src/cli/main.py
- [x] T021 [US1] Implement task confirmation message after successful addition in src/cli/main.py
- [x] T022 [US1] Add input validation for task title in src/lib/utils.py
- [x] T023 [US1] Handle optional description input in src/cli/main.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View All Tasks (Priority: P2)

**Goal**: Enable users to view all tasks with their completion status to see what they need to do and what they've completed

**Independent Test**: Can be fully tested by adding several tasks and then viewing the complete list. This delivers the core value of task visibility.

### Implementation for User Story 2

- [x] T024 [P] [US2] Implement get_all_tasks method in TaskService in src/services/task_service.py
- [x] T025 [US2] Add 'View Tasks' option to CLI menu in src/cli/main.py
- [x] T026 [US2] Implement view tasks functionality in CLI to display all tasks in src/cli/main.py
- [x] T027 [US2] Format task display with ID, title, description (if present), and completion status in src/cli/main.py
- [x] T028 [US2] Handle empty task list scenario with appropriate message in src/cli/main.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Mark Task Complete/Incomplete (Priority: P3)

**Goal**: Enable users to mark a task as complete or incomplete to track their progress

**Independent Test**: Can be fully tested by marking a task as complete and then as incomplete, verifying the status changes correctly. This delivers the value of task management.

### Implementation for User Story 3

- [x] T029 [P] [US3] Implement mark_task_complete method in TaskService in src/services/task_service.py
- [x] T030 [P] [US3] Implement mark_task_incomplete method in TaskService in src/services/task_service.py
- [x] T031 [US3] Add 'Mark Complete' option to CLI menu in src/cli/main.py
- [x] T032 [US3] Add 'Mark Incomplete' option to CLI menu in src/cli/main.py
- [x] T033 [US3] Implement mark complete functionality in CLI with user prompts in src/cli/main.py
- [x] T034 [US3] Implement mark incomplete functionality in CLI with user prompts in src/cli/main.py
- [x] T035 [US3] Handle invalid task ID input for marking tasks in src/cli/main.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: User Story 4 - Update Task Details (Priority: P4)

**Goal**: Enable users to update a task's title or description to keep their tasks accurate and relevant

**Independent Test**: Can be fully tested by updating a task's title or description and verifying the changes are reflected immediately. This delivers the value of task maintenance.

### Implementation for User Story 4

- [x] T036 [P] [US4] Implement update_task method in TaskService in src/services/task_service.py
- [x] T037 [US4] Add 'Update Task' option to CLI menu in src/cli/main.py
- [x] T038 [US4] Implement update task functionality in CLI with user prompts in src/cli/main.py
- [x] T039 [US4] Handle updating task title in CLI interface in src/cli/main.py
- [x] T040 [US4] Handle updating task description in CLI interface in src/cli/main.py
- [x] T041 [US4] Validate updated task title input in src/lib/utils.py
- [x] T042 [US4] Handle invalid task ID input for updating tasks in src/cli/main.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 7: User Story 5 - Delete Task (Priority: P5)

**Goal**: Enable users to delete a task when they no longer need to track it

**Independent Test**: Can be fully tested by deleting a task and verifying it no longer appears in the task list. This delivers the value of task management.

### Implementation for User Story 5

- [x] T043 [P] [US5] Implement delete_task method in TaskService in src/services/task_service.py
- [x] T044 [US5] Add 'Delete Task' option to CLI menu in src/cli/main.py
- [x] T045 [US5] Implement delete task functionality in CLI with user prompts in src/cli/main.py
- [x] T046 [US5] Confirm task deletion with user in src/cli/main.py
- [x] T047 [US5] Handle invalid task ID input for deleting tasks in src/cli/main.py
- [x] T048 [US5] Handle attempt to delete already deleted task in src/services/task_service.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T049 [P] Add comprehensive error handling for all user inputs in src/lib/utils.py
- [x] T050 [P] Implement validation for all user inputs according to requirements in src/lib/utils.py
- [x] T051 Add proper error messages for edge cases in src/cli/main.py
- [x] T052 Handle non-numeric ID input gracefully in src/cli/main.py
- [x] T053 Add documentation strings to all functions and classes
- [x] T054 [P] Write unit tests for Task model in tests/unit/test_task.py
- [x] T055 [P] Write unit tests for TaskService in tests/unit/test_task_service.py
- [x] T056 Write integration tests for CLI functionality in tests/integration/test_cli.py
- [x] T057 Run validation against quickstart.md usage scenarios
- [x] T058 Perform end-to-end testing of all functionality

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-7)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3 → P4 → P5)
- **Polish (Phase 8)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - May integrate with previous stories but should be independently testable
- **User Story 5 (P5)**: Can start after Foundational (Phase 2) - May integrate with previous stories but should be independently testable

### Within Each User Story

- Models before services
- Services before CLI implementation
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members
- Tasks T049-T058 in Phase 8 can run in parallel where they don't depend on each other

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
3. Stories complete and integrate independently

### Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify functionality works after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence