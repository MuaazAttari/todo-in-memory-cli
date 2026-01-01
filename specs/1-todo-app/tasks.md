---
description: "Task list for Todo In-Memory Python Console App implementation"
---

# Tasks: Todo In-Memory Python Console App

**Input**: Design documents from `/specs/1-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Tests are included as requested in the feature specification.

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

- [X] T001 Create project structure per implementation plan in src/
- [X] T002 Initialize Python project with pyproject.toml
- [X] T003 [P] Create README.md with project description, setup, and execution instructions
- [X] T004 [P] Create CLAUDE.md describing Claude Code usage and workflow expectations
- [X] T005 Create requirements.txt (empty - standard library only)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T006 Create src/todo/ directory structure
- [X] T007 [P] Create src/todo/models.py with Task class structure
- [X] T008 [P] Create src/todo/service.py with TodoService class structure
- [X] T009 [P] Create src/todo/cli.py with CLI interface structure
- [X] T010 Create src/main.py as application entry point
- [X] T011 Create tests/unit/ directory structure
- [X] T012 Create tests/integration/ directory structure
- [X] T013 Create tests/conftest.py for test configuration

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add Task (Priority: P1) 🎯 MVP

**Goal**: User can add a new task with a title and it gets stored in memory with a unique ID

**Independent Test**: User can run `python src/main.py add "Test task"` and see the task added with a unique ID

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T014 [P] [US1] Unit test for Task model creation in tests/unit/test_models.py
- [X] T015 [P] [US1] Unit test for TodoService add_task method in tests/unit/test_service.py
- [X] T016 [P] [US1] Integration test for adding task via CLI in tests/integration/test_end_to_end.py

### Implementation for User Story 1

- [X] T017 [P] [US1] Implement Task model with id, title, completed fields in src/todo/models.py
- [X] T018 [US1] Implement TodoService.add_task method in src/todo/service.py
- [X] T019 [US1] Implement CLI add command in src/todo/cli.py
- [X] T020 [US1] Connect CLI add command to service in src/todo/cli.py
- [X] T021 [US1] Add CLI argument parsing for add command in src/main.py
- [X] T022 [US1] Add validation for non-empty task title in src/todo/service.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View All Tasks (Priority: P2)

**Goal**: User can view all tasks with their ID, title, and completion status

**Independent Test**: User can run `python src/main.py list` and see all tasks formatted with ID, title, and status

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [X] T023 [P] [US2] Unit test for TodoService get_all_tasks method in tests/unit/test_service.py
- [X] T024 [P] [US2] Integration test for listing tasks via CLI in tests/integration/test_end_to_end.py

### Implementation for User Story 2

- [X] T025 [US2] Implement TodoService.get_all_tasks method in src/todo/service.py
- [X] T026 [US2] Implement CLI list command in src/todo/cli.py
- [X] T027 [US2] Connect CLI list command to service in src/todo/cli.py
- [X] T028 [US2] Add CLI argument parsing for list command in src/main.py
- [X] T029 [US2] Format output to show ID, title, and completion status in src/todo/cli.py
- [X] T030 [US2] Handle empty state gracefully in src/todo/service.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Update Task (Priority: P3)

**Goal**: User can update an existing task's title using its ID

**Independent Test**: User can run `python src/main.py update 1 "Updated task"` and see the task title updated

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [X] T031 [P] [US3] Unit test for TodoService update_task method in tests/unit/test_service.py
- [X] T032 [P] [US3] Integration test for updating task via CLI in tests/integration/test_end_to_end.py

### Implementation for User Story 3

- [X] T033 [US3] Implement TodoService.update_task method in src/todo/service.py
- [X] T034 [US3] Implement CLI update command in src/todo/cli.py
- [X] T035 [US3] Connect CLI update command to service in src/todo/cli.py
- [X] T036 [US3] Add CLI argument parsing for update command in src/main.py
- [X] T037 [US3] Add validation for invalid task ID in src/todo/service.py
- [X] T038 [US3] Add validation for non-empty new title in src/todo/service.py

**Checkpoint**: All user stories US1, US2, and US3 should now be independently functional

---

## Phase 6: User Story 4 - Delete Task (Priority: P4)

**Goal**: User can delete a task using its ID

**Independent Test**: User can run `python src/main.py delete 1` and see the task removed from the list

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [X] T039 [P] [US4] Unit test for TodoService delete_task method in tests/unit/test_service.py
- [X] T040 [P] [US4] Integration test for deleting task via CLI in tests/integration/test_end_to_end.py

### Implementation for User Story 4

- [X] T041 [US4] Implement TodoService.delete_task method in src/todo/service.py
- [X] T042 [US4] Implement CLI delete command in src/todo/cli.py
- [X] T043 [US4] Connect CLI delete command to service in src/todo/cli.py
- [X] T044 [US4] Add CLI argument parsing for delete command in src/main.py
- [X] T045 [US4] Add validation for invalid task ID in src/todo/service.py

**Checkpoint**: All user stories US1, US2, US3, and US4 should now be independently functional

---

## Phase 7: User Story 5 - Mark Task as Complete (Priority: P5)

**Goal**: User can mark a task as complete using its ID

**Independent Test**: User can run `python src/main.py complete 1` and see the task marked as complete

### Tests for User Story 5 (OPTIONAL - only if tests requested) ⚠️

- [X] T046 [P] [US5] Unit test for TodoService mark_task_complete method in tests/unit/test_service.py
- [X] T047 [P] [US5] Integration test for marking task complete via CLI in tests/integration/test_end_to_end.py

### Implementation for User Story 5

- [X] T048 [US5] Implement TodoService.mark_task_complete method in src/todo/service.py
- [X] T049 [US5] Implement CLI complete command in src/todo/cli.py
- [X] T050 [US5] Connect CLI complete command to service in src/todo/cli.py
- [X] T051 [US5] Add CLI argument parsing for complete command in src/main.py
- [X] T052 [US5] Add validation for invalid task ID in src/todo/service.py
- [X] T053 [US5] Handle re-marking completed task without errors in src/todo/service.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T054 [P] Documentation updates in README.md
- [X] T055 Error handling for invalid task IDs throughout CLI in src/todo/cli.py
- [X] T056 [P] Add CLI help messages and usage instructions in src/main.py
- [X] T057 [P] Additional unit tests in tests/unit/ for edge cases
- [X] T058 [P] Add logging for user actions in src/todo/service.py
- [X] T059 Run quickstart validation to ensure all commands work as expected
- [X] T060 Code cleanup and refactoring for readability

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3 → P4 → P5)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable
- **User Story 5 (P5)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3/US4 but should be independently testable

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
Task: "Unit test for Task model creation in tests/unit/test_models.py"
Task: "Unit test for TodoService add_task method in tests/unit/test_service.py"
Task: "Integration test for adding task via CLI in tests/integration/test_end_to_end.py"

# Launch all models for User Story 1 together:
Task: "Implement Task model with id, title, completed fields in src/todo/models.py"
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

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence