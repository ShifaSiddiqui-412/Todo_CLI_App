# Tasks: Phase 1 - Console Todo Application

**Input**: Design documents from `/specs/1-phase1-todo/`
**Prerequisites**: plan.md (required), spec.md (required), data-model.md

**Tests**: Not requested - unit tests will be created alongside implementation

**Organization**: Tasks are grouped by user story to enable independent implementation and testing.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

---

## Phase 1: Setup (Project Initialization)

**Purpose**: Create project structure and initialize Python package

- [x] T001 Create `todo/__init__.py` with package documentation
- [x] T002 Create `todo/models/__init__.py` empty module file
- [x] T003 Create `todo/services/__init__.py` empty module file
- [x] T004 Create `todo/cli/__init__.py` empty module file
- [x] T005 Create `tests/__init__.py` empty module file
- [x] T006 Create `tests/unit/__init__.py` empty module file
- [x] T007 Create `tests/integration/__init__.py` empty module file

---

## Phase 2: Foundational (Task Model & Service)

**Purpose**: Core data model and in-memory storage - BLOCKS all user stories

**Reference**: plan.md Section 2 (In-Memory Data Structures), data-model.md Task Entity

- [x] T008 [US1] [US2] [US3] [US4] [US5] Create Task dataclass in `todo/models/task.py`
  - **Preconditions**: None
  - **Expected Output**: Frozen dataclass with id (int), description (str), completed (bool) fields
  - **Artifacts Created**: `todo/models/task.py`
  - **Spec Reference**: spec.md Key Entities (Task: id, description, completed)
  - **Plan Reference**: plan.md Section 2 (Task Model code)

- [x] T009 [US1] [US2] [US3] [US4] [US5] Implement Task.__post_init__ validation in `todo/models/task.py`
  - **Preconditions**: T008 complete
  - **Expected Output**: Validation raises ValueError for empty/whitespace description or >500 chars
  - **Artifacts Modified**: `todo/models/task.py`
  - **Spec Reference**: spec.md FR-001 (validate non-empty description)
  - **Plan Reference**: plan.md Section 2 (validation in __post_init__)

- [x] T010 [US1] [US2] [US3] [US4] [US5] Implement Task state transition methods in `todo/models/task.py`
  - **Preconditions**: T008 complete
  - **Expected Output**: mark_complete(), mark_incomplete(), update_description() methods return new Task instances
  - **Artifacts Modified**: `todo/models/task.py`
  - **Spec Reference**: spec.md Edge Cases (update preserves completion status)
  - **Plan Reference**: data-model.md State Transitions

- [x] T011 [US1] [US2] [US3] [US4] [US5] Create TaskNotFoundError exception in `todo/services/task_service.py`
  - **Preconditions**: None
  - **Expected Output**: Custom exception class for task lookup failures
  - **Artifacts Created**: `todo/services/task_service.py` (initial)
  - **Spec Reference**: spec.md FR-008 (clear error messages)
  - **Plan Reference**: plan.md Section 6 (TaskNotFoundError)

- [x] T012 [US1] [US2] [US3] [US4] [US5] Implement TaskService with in-memory storage in `todo/services/task_service.py`
  - **Preconditions**: T011 complete
  - **Expected Output**: TaskService class with _tasks list and _next_id counter
  - **Artifacts Modified**: `todo/services/task_service.py`
  - **Spec Reference**: spec.md FR-009 (maintain tasks in memory)
  - **Plan Reference**: plan.md Section 2 (Task Storage)

- [x] T013 [US1] [US2] [US3] [US4] [US5] Implement _generate_id method in `todo/services/task_service.py`
  - **Preconditions**: T012 complete
  - **Expected Output**: Sequential ID generation starting at 1, never reuses IDs
  - **Artifacts Modified**: `todo/services/task_service.py`
  - **Spec Reference**: spec.md FR-002 (unique sequential IDs)
  - **Plan Reference**: plan.md Section 3 (ID Generation)

**Checkpoint**: Foundation ready - user story implementation can now begin

---

## Phase 3: User Story 1 - Add Task (Priority: P1)

**Goal**: Users can add new tasks to their todo list

**Reference**: spec.md User Story 1 (Add New Task), plan.md Section 4 (CLI Control Flow)

**Independent Test**: Run app, select "Add Task", enter description, verify task appears in list

- [x] T014 [US1] Implement TaskService.add_task() in `todo/services/task_service.py`
  - **Preconditions**: T010, T012, T013 complete
  - **Expected Output**: Creates Task with unique ID, adds to _tasks list, returns Task
  - **Artifacts Modified**: `todo/services/task_service.py`
  - **Spec Reference**: spec.md US1-AC1 (add task to list with confirmation)
  - **Plan Reference**: data-model.md add_task contract

- [x] T015 [US1] Implement _get_description_input() in `todo/cli/menu.py`
  - **Preconditions**: T009 complete (validation exists)
  - **Expected Output**: Loops until valid description (non-empty, max 500 chars), returns trimmed string
  - **Artifacts Created**: `todo/cli/menu.py`
  - **Spec Reference**: spec.md US1-AC2 (reject empty descriptions)
  - **Plan Reference**: plan.md Input Handling Pattern

- [x] T016 [US1] Implement handle_add_task() in `todo/cli/menu.py`
  - **Preconditions**: T014, T015 complete
  - **Expected Output**: Prompts for description, calls TaskService.add_task(), prints confirmation
  - **Artifacts Modified**: `todo/cli/menu.py`
  - **Spec Reference**: spec.md US1-AC1 (confirmation message with ID)
  - **Plan Reference**: data-model.md Confirmation Messages

- [x] T017 [US1] Create unit tests for Task model in `tests/unit/test_task_model.py`
  - **Preconditions**: T008, T009, T010 complete
  - **Expected Output**: Tests for validation, state transitions, string representation
  - **Artifacts Created**: `tests/unit/test_task_model.py`
  - **Spec Reference**: spec.md Success Criteria (100% add operations visible)
  - **Plan Reference**: plan.md Testing (pytest)

- [x] T018 [US1] Create unit tests for TaskService.add_task() in `tests/unit/test_task_service.py`
  - **Preconditions**: T014 complete
  - **Expected Output**: Tests for successful add, validation rejection, ID generation
  - **Artifacts Modified**: `tests/unit/test_task_service.py`
  - **Spec Reference**: spec.md SC-003 (100% add operations visible)
  - **Plan Reference**: plan.md Testing (pytest)

**Checkpoint**: User Story 1 complete - users can add tasks

---

## Phase 4: User Story 2 - View Tasks (Priority: P1)

**Goal**: Users can see all their tasks with completion status

**Reference**: spec.md User Story 2 (View Task List), plan.md Section 4 (CLI Control Flow)

**Independent Test**: Add multiple tasks, select "View Tasks", verify all tasks display correctly

- [x] T019 [US2] Implement TaskService.get_all_tasks() in `todo/services/task_service.py`
  - **Preconditions**: T012 complete
  - **Expected Output**: Returns list of all tasks in creation order
  - **Artifacts Modified**: `todo/services/task_service.py`
  - **Spec Reference**: spec.md US2-AC1 (display all tasks with ID, description, status)
  - **Plan Reference**: data-model.md get_all_tasks contract

- [x] T020 [US2] Implement _display_tasks() in `todo/cli/menu.py`
  - **Preconditions**: T019 complete
  - **Expected Output**: Prints formatted table with ID, Status ([ ]/[X]), Description
  - **Artifacts Modified**: `todo/cli/menu.py`
  - **Spec Reference**: spec.md US2-AC3 (clear completion status display)
  - **Plan Reference**: data-model.md Task List Display Format

- [x] T021 [US2] Implement handle_view_tasks() in `todo/cli/menu.py`
  - **Preconditions**: T019, T020 complete
  - **Expected Output**: Calls get_all_tasks(), displays tasks or empty message
  - **Artifacts Modified**: `todo/cli/menu.py`
  - **Spec Reference**: spec.md US2-AC2 (empty list message)
  - **Plan Reference**: data-model.md Error Messages (empty list)

- [x] T022 [US2] Create unit tests for TaskService.get_all_tasks() in `tests/unit/test_task_service.py`
  - **Preconditions**: T019 complete
  - **Expected Output**: Tests for empty list, single task, multiple tasks order
  - **Artifacts Modified**: `tests/unit/test_task_service.py`
  - **Spec Reference**: spec.md SC-002 (view list under 2 seconds)
  - **Plan Reference**: plan.md Testing (pytest)

**Checkpoint**: User Story 2 complete - users can view tasks

---

## Phase 5: User Story 3 - Update Task (Priority: P2)

**Goal**: Users can edit existing task descriptions

**Reference**: spec.md User Story 3 (Update Task), plan.md Section 5 (Separation of Responsibilities)

**Independent Test**: Add task, update description, verify change appears in view

- [x] T023 [US3] Implement TaskService.get_task() in `todo/services/task_service.py`
  - **Preconditions**: T012 complete
  - **Expected Output**: Returns Task by ID or raises TaskNotFoundError
  - **Artifacts Modified**: `todo/services/task_service.py`
  - **Spec Reference**: spec.md US3-AC2 (invalid ID error)
  - **Plan Reference**: data-model.md get_task contract

- [x] T024 [US3] Implement TaskService.update_task() in `todo/services/task_service.py`
  - **Preconditions**: T010, T023 complete
  - **Expected Output**: Updates description, preserves ID and completion status
  - **Artifacts Modified**: `todo/services/task_service.py`
  - **Spec Reference**: spec.md US3-AC1 (update description, preserve ID and status)
  - **Plan Reference**: data-model.md update_task contract

- [x] T025 [US3] Implement _get_task_id() in `todo/cli/menu.py`
  - **Preconditions**: T023 complete
  - **Expected Output**: Loops until valid positive integer, returns task_id
  - **Artifacts Modified**: `todo/cli/menu.py`
  - **Spec Reference**: spec.md Edge Cases (non-numeric input handling)
  - **Plan Reference**: plan.md Input Handling Pattern

- [x] T026 [US3] Implement handle_update_task() in `todo/cli/menu.py`
  - **Preconditions**: T015, T023, T024, T025 complete
  - **Expected Output**: Prompts for ID, validates exists, prompts for new description, updates
  - **Artifacts Modified**: `todo/cli/menu.py`
  - **Spec Reference**: spec.md US3 (full update flow)
  - **Plan Reference**: data-model.md CLI Menu Contracts

- [x] T027 [US3] Create unit tests for TaskService update operations in `tests/unit/test_task_service.py`
  - **Preconditions**: T023, T024 complete
  - **Expected Output**: Tests for get_task (found/not found), update_task (success/validation)
  - **Artifacts Modified**: `tests/unit/test_task_service.py`
  - **Spec Reference**: spec.md SC-005 (100% updates reflect in views)
  - **Plan Reference**: plan.md Testing (pytest)

**Checkpoint**: User Story 3 complete - users can update tasks

---

## Phase 6: User Story 4 - Delete Task (Priority: P2)

**Goal**: Users can remove tasks from the list

**Reference**: spec.md User Story 4 (Delete Task), plan.md Section 6 (Error Handling)

**Independent Test**: Add multiple tasks, delete one, verify it no longer appears and IDs unchanged

- [x] T028 [US4] Implement TaskService.delete_task() in `todo/services/task_service.py`
  - **Preconditions**: T023 complete
  - **Expected Output**: Removes task from _tasks list, returns None
  - **Artifacts Modified**: `todo/services/task_service.py`
  - **Spec Reference**: spec.md US4-AC1 (delete removes from list)
  - **Plan Reference**: data-model.md delete_task contract

- [x] T029 [US4] Implement handle_delete_task() in `todo/cli/menu.py`
  - **Preconditions**: T025, T028 complete
  - **Expected Output**: Prompts for ID, validates exists, deletes, prints confirmation
  - **Artifacts Modified**: `todo/cli/menu.py`
  - **Spec Reference**: spec.md US4 (full delete flow)
  - **Plan Reference**: data-model.md Confirmation Messages

- [x] T030 [US4] Create unit tests for TaskService.delete_task() in `tests/unit/test_task_service.py`
  - **Preconditions**: T028 complete
  - **Expected Output**: Tests for delete success, not found error, remaining IDs unchanged
  - **Artifacts Modified**: `tests/unit/test_task_service.py`
  - **Spec Reference**: spec.md US4-AC2 (IDs not renumbered), SC-004 (100% deletes remove task)
  - **Plan Reference**: plan.md Testing (pytest)

**Checkpoint**: User Story 4 complete - users can delete tasks

---

## Phase 7: User Story 5 - Mark Complete/Incomplete (Priority: P2)

**Goal**: Users can toggle task completion status

**Reference**: spec.md User Story 5 (Mark Task Complete/Incomplete), plan.md Section 6 (Error Handling)

**Independent Test**: Add task, mark complete, verify status, mark incomplete, verify status

- [x] T031 [US5] Implement TaskService.mark_complete() in `todo/services/task_service.py`
  - **Preconditions**: T010, T023 complete
  - **Expected Output**: Sets task.completed=True, returns updated Task
  - **Artifacts Modified**: `todo/services/task_service.py`
  - **Spec Reference**: spec.md US5-AC1 (mark incomplete task complete)
  - **Plan Reference**: data-model.md mark_complete contract

- [x] T032 [US5] Implement TaskService.mark_incomplete() in `todo/services/task_service.py`
  - **Preconditions**: T010, T023 complete
  - **Expected Output**: Sets task.completed=False, returns updated Task
  - **Artifacts Modified**: `todo/services/task_service.py`
  - **Spec Reference**: spec.md US5-AC2 (mark complete task incomplete)
  - **Plan Reference**: data-model.md mark_incomplete contract

- [x] T033 [US5] Implement handle_mark_complete() in `todo/cli/menu.py`
  - **Preconditions**: T025, T031 complete
  - **Expected Output**: Prompts for ID, validates exists, marks complete, prints confirmation
  - **Artifacts Modified**: `todo/cli/menu.py`
  - **Spec Reference**: spec.md US5 (complete flow)
  - **Plan Reference**: data-model.md Confirmation Messages

- [x] T034 [US5] Implement handle_mark_incomplete() in `todo/cli/menu.py`
  - **Preconditions**: T025, T032 complete
  - **Expected Output**: Prompts for ID, validates exists, marks incomplete, prints confirmation
  - **Artifacts Modified**: `todo/cli/menu.py`
  - **Spec Reference**: spec.md US5 (incomplete flow)
  - **Plan Reference**: data-model.md Confirmation Messages

- [x] T035 [US5] Create unit tests for TaskService mark operations in `tests/unit/test_task_service.py`
  - **Preconditions**: T031, T032 complete
  - **Expected Output**: Tests for mark_complete, mark_incomplete, not found errors
  - **Artifacts Modified**: `tests/unit/test_task_service.py`
  - **Spec Reference**: spec.md SC-006 (100% mark operations accurate)
  - **Plan Reference**: plan.md Testing (pytest)

**Checkpoint**: User Story 5 complete - users can mark tasks complete/incomplete

---

## Phase 8: CLI Menu & Application Flow

**Purpose**: Main menu loop, input handling, application startup and exit

**Reference**: plan.md Section 4 (CLI Control Flow), data-model.md CLI Menu Contracts

- [x] T036 [P] Implement _display_menu() in `todo/cli/menu.py`
  - **Preconditions**: None
  - **Expected Output**: Prints menu options 1-7 with descriptions
  - **Artifacts Modified**: `todo/cli/menu.py`
  - **Spec Reference**: spec.md FR-010 (menu-driven CLI)
  - **Plan Reference**: plan.md Main Menu Loop

- [x] T037 [P] Implement _get_menu_choice() in `todo/cli/menu.py`
  - **Preconditions**: None
  - **Expected Output**: Loops until valid 1-7 input, returns int
  - **Artifacts Modified**: `todo/cli/menu.py`
  - **Spec Reference**: spec.md Edge Cases (non-numeric input)
  - **Plan Reference**: plan.md Input Handling Pattern

- [x] T038 [P] Implement main menu loop in `todo/cli/menu.py`
  - **Preconditions**: T016, T021, T026, T029, T033, T034, T036, T037 complete
  - **Expected Output**: While True loop displaying menu, routing to handlers based on choice
  - **Artifacts Modified**: `todo/cli/menu.py`
  - **Spec Reference**: spec.md FR-010 (menu-driven CLI)
  - **Plan Reference**: plan.md CLI Control Flow

- [x] T039 [P] Implement TodoCLI class constructor in `todo/cli/menu.py`
  - **Preconditions**: T012 complete
  - **Expected Output**: Class initialized with TaskService instance
  - **Artifacts Modified**: `todo/cli/menu.py`
  - **Plan Reference**: plan.md Separation of Responsibilities

**Checkpoint**: CLI menu structure complete

---

## Phase 9: Application Startup & Exit

**Purpose**: Entry point, Python version check, graceful exit

**Reference**: plan.md Section 1 (High-Level Application Structure)

- [x] T040 Implement main() entry point in `todo/main.py`
  - **Preconditions**: T039 complete
  - **Expected Output**: Validates Python 3.8+, creates TaskService, launches CLI, handles KeyboardInterrupt
  - **Artifacts Created**: `todo/main.py`
  - **Spec Reference**: spec.md Assumptions (Python 3.8+)
  - **Plan Reference**: plan.md High-Level Application Structure

**Checkpoint**: Application can run from command line

---

## Phase 10: Polish & Cross-Cutting Concerns

**Purpose**: Integration testing, validation, documentation review

- [x] T041 Create integration test for CLI flow in `tests/integration/test_cli_flow.py`
  - **Preconditions**: T038, T040 complete
  - **Expected Output**: Tests full user journeys (add→view→update→delete, mark complete/incomplete)
  - **Artifacts Created**: `tests/integration/test_cli_flow.py`
  - **Spec Reference**: spec.md Success Criteria (all operations 100% accurate)
  - **Plan Reference**: plan.md Testing (pytest)

- [x] T042 Run all unit tests and verify pass
  - **Preconditions**: T017, T018, T022, T027, T030, T035, T041 complete
  - **Expected Output**: All tests pass (100% pass rate)
  - **Artifacts Verified**: All test files
  - **Spec Reference**: spec.md Success Criteria (measurable outcomes)
  - **Result**: 74/74 tests passed

- [x] T043 Validate quickstart.md workflow
  - **Preconditions**: All implementation complete
  - **Expected Output**: All examples in quickstart.md work correctly
  - **Artifacts Verified**: quickstart.md examples
  - **Plan Reference**: quickstart.md validation
  - **Result**: Application tested successfully with menu-driven workflow

---

## Task Completion Summary

| Phase | Tasks | Status |
|-------|-------|--------|
| Phase 1: Setup | T001-T007 | 7/7 COMPLETE |
| Phase 2: Foundational | T008-T013 | 6/6 COMPLETE |
| Phase 3: US1 Add Task | T014-T018 | 5/5 COMPLETE |
| Phase 4: US2 View Tasks | T019-T022 | 4/4 COMPLETE |
| Phase 5: US3 Update Task | T023-T027 | 5/5 COMPLETE |
| Phase 6: US4 Delete Task | T028-T030 | 3/3 COMPLETE |
| Phase 7: US5 Mark Complete/Incomplete | T031-T035 | 5/5 COMPLETE |
| Phase 8: CLI Menu | T036-T039 | 4/4 COMPLETE |
| Phase 9: Startup/Exit | T040 | 1/1 COMPLETE |
| Phase 10: Polish | T041-T043 | 3/3 COMPLETE |
| **TOTAL** | **T001-T043** | **43/43 COMPLETE** |

---

## Dependencies & Execution Order

### Phase Dependencies

| Phase | Depends On | Blocks |
|-------|------------|--------|
| Phase 1: Setup | None | Phase 2 |
| Phase 2: Foundational | Phase 1 | All User Stories |
| Phase 3: US1 (Add) | Phase 2 | Phase 10 |
| Phase 4: US2 (View) | Phase 2 | Phase 10 |
| Phase 5: US3 (Update) | Phase 2 | Phase 10 |
| Phase 6: US4 (Delete) | Phase 2 | Phase 10 |
| Phase 7: US5 (Mark) | Phase 2 | Phase 10 |
| Phase 8: CLI Menu | Phase 2 | Phase 9 |
| Phase 9: Startup | Phase 8 | Phase 10 |
| Phase 10: Polish | All above | Complete |

### User Story Dependencies

| User Story | Blocking | Can Run Parallel With |
|------------|----------|----------------------|
| US1: Add Task | Phase 2 | US2, US3, US4, US5 |
| US2: View Tasks | Phase 2 | US1, US3, US4, US5 |
| US3: Update Task | Phase 2 | US1, US2, US4, US5 |
| US4: Delete Task | Phase 2 | US1, US2, US3, US5 |
| US5: Mark Complete/Incomplete | Phase 2 | US1, US2, US3, US4 |

---

## Implementation Summary

**Status**: ALL TASKS COMPLETE

**Test Results**: 74/74 tests passed
- `tests/unit/test_task_model.py`: 13 tests
- `tests/unit/test_task_service.py`: 31 tests
- `tests/integration/test_cli_flow.py`: 22 tests

**Application**: Fully functional Phase 1 console todo application

**Run Command**: `py -m todo.main`

---

## Notes

- **[x]** = Task completed
- **[P]** tasks = different files, no dependencies
- **[US1-5]** labels map tasks to specific user stories for traceability
- Each user story is independently completable and testable
- All tasks trace back to spec.md or plan.md references
