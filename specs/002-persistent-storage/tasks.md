# Tasks: Persistent Todo Storage

**Input**: Design documents from `/specs/002-persistent-storage/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create project structure per implementation plan in src/models/, src/services/, src/cli/, src/lib/
- [ ] T002 Initialize Python 3.11 project with standard library dependencies only
- [ ] T003 [P] Configure linting and formatting tools for Python project

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [ ] T004 [P] Create Task model with serialization methods in src/models/task.py
- [ ] T005 [P] Implement storage utilities in src/lib/storage.py
- [ ] T006 Create persistence service interface in src/services/persistence.py
- [ ] T007 Configure error handling and logging infrastructure for file operations
- [ ] T008 Setup environment configuration for storage file location

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Persistent Task Storage (Priority: P1) 🎯 MVP

**Goal**: Enable tasks to persist across application restarts so users don't lose their work when closing and reopening the application

**Independent Test**: Adding tasks, closing the application, restarting it, and verifying that the tasks are still present and accessible

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

- [ ] T009 [P] [US1] Contract test for persistence service in tests/contract/test_persistence.py
- [ ] T010 [P] [US1] Integration test for task persistence across restarts in tests/integration/test_task_persistence.py

### Implementation for User Story 1

- [ ] T011 [P] [US1] Extend Task model with JSON serialization methods in src/models/task.py
- [ ] T012 [US1] Implement save_tasks method in src/services/persistence.py
- [ ] T013 [US1] Implement load_tasks method in src/services/persistence.py
- [ ] T014 [US1] Integrate persistence service with CLI application in src/cli/main.py
- [ ] T015 [US1] Add validation for task properties preservation across restarts
- [ ] T016 [US1] Add logging for persistence operations

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Automatic Task Loading on Startup (Priority: P1)

**Goal**: Automatically load existing tasks when the application starts so users can immediately see and continue working with their tasks

**Independent Test**: Starting the application and verifying that previously saved tasks are automatically loaded and displayed without requiring any additional user action

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [ ] T017 [P] [US2] Contract test for startup loading in tests/contract/test_startup_loading.py
- [ ] T018 [P] [US2] Integration test for automatic loading on startup in tests/integration/test_startup_loading.py

### Implementation for User Story 2

- [ ] T019 [P] [US2] Create storage path utility in src/lib/storage.py
- [ ] T020 [US2] Implement get_storage_path method in src/services/persistence.py
- [ ] T021 [US2] Integrate automatic loading on application startup in src/cli/main.py
- [ ] T022 [US2] Handle case where no existing tasks exist (empty task list)
- [ ] T023 [US2] Add error handling for missing storage file at startup

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Task Persistence During Session (Priority: P2)

**Goal**: Save tasks automatically after each modification (add, update, delete, toggle completion) so users don't lose their work if the application crashes

**Independent Test**: Performing various task operations (add, update, delete, toggle) and verifying that these changes are preserved even if the application is terminated unexpectedly

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T024 [P] [US3] Contract test for immediate persistence after operations in tests/contract/test_immediate_persistence.py
- [ ] T025 [P] [US3] Integration test for data safety during unexpected termination in tests/integration/test_data_safety.py

### Implementation for User Story 3

- [ ] T026 [P] [US3] Update Task model with updated_at timestamp management in src/models/task.py
- [ ] T027 [US3] Modify add operation to trigger immediate save in src/cli/main.py
- [ ] T028 [US3] Modify update operation to trigger immediate save in src/cli/main.py
- [ ] T029 [US3] Modify delete operation to trigger immediate save in src/cli/main.py
- [ ] T030 [US3] Modify toggle completion operation to trigger immediate save in src/cli/main.py
- [ ] T031 [US3] Add error handling for failed save operations during session

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T032 [P] Documentation updates in docs/
- [ ] T033 Code cleanup and refactoring
- [ ] T034 Performance optimization for save/load operations
- [ ] T035 [P] Additional unit tests in tests/unit/test_task.py and tests/unit/test_persistence.py
- [ ] T036 Security hardening for file access
- [ ] T037 Run quickstart.md validation

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Contract test for persistence service in tests/contract/test_persistence.py"
Task: "Integration test for task persistence across restarts in tests/integration/test_task_persistence.py"

# Launch all models for User Story 1 together:
Task: "Extend Task model with JSON serialization methods in src/models/task.py"
```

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
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence