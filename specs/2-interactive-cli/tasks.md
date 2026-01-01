---
description: "Task list for Interactive CLI Mode feature implementation"
---

# Tasks: Interactive CLI Mode for Todo App

**Input**: Design documents from `/specs/2-interactive-cli/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/
**Note**: Since this is an enhancement to existing functionality, we'll build upon the existing codebase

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

**Purpose**: Prepare for Interactive CLI implementation by reviewing existing codebase

- [ ] T101 Review existing CLI implementation in src/todo/cli.py
- [ ] T102 Review existing main entry point in src/main.py
- [ ] T103 [P] Review existing service layer in src/todo/service.py
- [ ] T104 [P] Review existing models in src/todo/models.py

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY interactive user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T105 [P] Create interactive CLI methods in src/todo/cli.py
- [ ] T106 Update main.py to detect interactive mode when no arguments provided
- [ ] T107 Create menu display function in src/todo/cli.py
- [ ] T108 Create input validation utilities in src/todo/cli.py

**Checkpoint**: Foundation ready - interactive user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Start Interactive Mode (Priority: P1) 🎯 MVP

**Goal**: The system must start in interactive mode when executed without command-line arguments.

**Independent Test**: User runs `python src/main.py` without arguments and sees the interactive menu displayed immediately.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T109 [P] [US1] Unit test for interactive mode detection in tests/unit/test_cli.py
- [ ] T110 [P] [US1] Integration test for interactive mode startup in tests/integration/test_interactive.py

### Implementation for User Story 1

- [ ] T111 [US1] Implement interactive mode detection in src/main.py
- [ ] T112 [US1] Implement main interactive loop in src/todo/cli.py
- [ ] T113 [US1] Connect main entry point to interactive mode in src/main.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Display Interactive Menu (Priority: P2)

**Goal**: The system must display a persistent, clearly formatted menu with emoji-enhanced labels.

**Independent Test**: User runs interactive mode and sees a menu with options like "1. 📝 Add Task", "2. 📋 View All Tasks", etc.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [ ] T114 [P] [US2] Unit test for menu display function in tests/unit/test_cli.py
- [ ] T115 [P] [US2] Integration test for menu formatting in tests/integration/test_interactive.py

### Implementation for User Story 2

- [ ] T116 [US2] Implement menu display function with emoji-enhanced labels in src/todo/cli.py
- [ ] T117 [US2] Define menu options structure in src/todo/cli.py
- [ ] T118 [US2] Format menu with proper spacing and readability in src/todo/cli.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Accept Numeric Input (Priority: P3)

**Goal**: The system must accept numeric user input for menu selection.

**Independent Test**: User enters "1" and the system processes the "Add Task" option, handles invalid input gracefully.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T119 [P] [US3] Unit test for numeric input handling in tests/unit/test_cli.py
- [ ] T120 [P] [US3] Unit test for invalid input validation in tests/unit/test_cli.py

### Implementation for User Story 3

- [ ] T121 [US3] Implement numeric input processing in src/todo/cli.py
- [ ] T122 [US3] Implement input validation for numeric selection in src/todo/cli.py
- [ ] T123 [US3] Implement error handling for invalid input in src/todo/cli.py

**Checkpoint**: All user stories US1, US2, and US3 should now be independently functional

---

## Phase 6: User Story 4 - Persistent Menu Display (Priority: P4)

**Goal**: The system must continuously loop and re-display the menu after each action.

**Independent Test**: After adding a task, the menu reappears and user can select another option.

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [ ] T124 [P] [US4] Unit test for menu persistence in tests/unit/test_cli.py
- [ ] T125 [P] [US4] Integration test for continuous menu loop in tests/integration/test_interactive.py

### Implementation for User Story 4

- [ ] T126 [US4] Implement persistent menu loop after actions in src/todo/cli.py
- [ ] T127 [US4] Ensure system remains in interactive mode until exit in src/todo/cli.py
- [ ] T128 [US4] Handle action completion and return to menu in src/todo/cli.py

**Checkpoint**: All user stories US1, US2, US3, and US4 should now be independently functional

---

## Phase 7: User Story 5 - Contextual Prompting (Priority: P5)

**Goal**: The system must prompt the user contextually for required task information.

**Independent Test**: When user selects "Add Task", the system prompts "Enter task title:" and validates the input.

### Tests for User Story 5 (OPTIONAL - only if tests requested) ⚠️

- [ ] T129 [P] [US5] Unit test for contextual prompting in tests/unit/test_cli.py
- [ ] T130 [P] [US5] Integration test for task information collection in tests/integration/test_interactive.py

### Implementation for User Story 5

- [ ] T131 [US5] Implement contextual prompts for add task in src/todo/cli.py
- [ ] T132 [US5] Implement contextual prompts for update task in src/todo/cli.py
- [ ] T133 [US5] Implement contextual prompts for delete task in src/todo/cli.py
- [ ] T134 [US5] Implement contextual prompts for mark complete in src/todo/cli.py
- [ ] T135 [US5] Add input validation for required information in src/todo/cli.py

**Checkpoint**: All user stories US1, US2, US3, US4, and US5 should now be independently functional

---

## Phase 8: User Story 6 - Graceful Exit (Priority: P6)

**Goal**: The system must provide a clearly labeled Exit option that terminates the program gracefully.

**Independent Test**: User selects "Exit" option and the application terminates cleanly without errors.

### Tests for User Story 6 (OPTIONAL - only if tests requested) ⚠️

- [ ] T136 [P] [US6] Unit test for exit functionality in tests/unit/test_cli.py
- [ ] T137 [P] [US6] Integration test for graceful exit in tests/integration/test_interactive.py

### Implementation for User Story 6

- [ ] T138 [US6] Implement exit option in menu in src/todo/cli.py
- [ ] T139 [US6] Implement graceful termination in src/todo/cli.py
- [ ] T140 [US6] Add exit confirmation message in src/todo/cli.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 9: Integration & Enhancement

**Purpose**: Integrate all interactive features with existing functionality

- [ ] T141 Connect interactive menu options to existing service methods in src/todo/cli.py
- [ ] T142 Ensure interactive mode reuses existing business logic in src/todo/cli.py
- [ ] T143 Add error handling for service layer exceptions in interactive mode in src/todo/cli.py
- [ ] T144 Test all interactive menu options with real data in src/todo/cli.py

---

## Phase 10: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T145 [P] Update README.md with interactive mode documentation
- [ ] T146 Error handling for invalid task IDs throughout interactive CLI in src/todo/cli.py
- [ ] T147 [P] Add CLI help messages and usage instructions for interactive mode in src/main.py
- [ ] T148 [P] Additional unit tests in tests/unit/ for interactive mode edge cases
- [ ] T149 Run quickstart validation to ensure interactive mode works as expected
- [ ] T150 Code cleanup and refactoring for readability in src/todo/cli.py

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3 → P4 → P5 → P6)
- **Integration (Phase 9)**: Depends on all user stories being complete
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable
- **User Story 5 (P5)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3/US4 but should be independently testable
- **User Story 6 (P6)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3/US4/US5 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 2

```bash
# Launch all tests for User Story 2 together (if tests requested):
Task: "Unit test for menu display function in tests/unit/test_cli.py"
Task: "Integration test for menu formatting in tests/integration/test_interactive.py"

# Launch menu implementation:
Task: "Implement menu display function with emoji-enhanced labels in src/todo/cli.py"
Task: "Define menu options structure in src/todo/cli.py"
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
7. Add User Story 6 → Test independently → Deploy/Demo
8. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
   - Developer F: User Story 6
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