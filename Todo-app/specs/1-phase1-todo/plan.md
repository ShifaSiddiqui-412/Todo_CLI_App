# Implementation Plan: Phase 1 - Console Todo Application

**Branch**: `1-phase1-todo` | **Date**: 2026-01-01 | **Spec**: [spec.md](./spec.md)

**Input**: Feature specification for in-memory Python console todo application

## Summary

Single-user Python console application providing CRUD operations for todo tasks. All data stored in-memory (Python list) with no persistence beyond session. Menu-driven CLI with 5 core operations: Add, View, Update, Delete, and Mark Complete/Incomplete.

## Technical Context

**Language/Version**: Python 3.8+
**Primary Dependencies**: None (standard library only)
**Storage**: In-memory Python list (no database)
**Testing**: pytest (standard library unittest as fallback)
**Target Platform**: Terminal/Console (cross-platform Python)
**Project Type**: Single script console application
**Performance Goals**: Instant response (<1s for all operations)
**Constraints**: No DB, no files, no web frameworks, Phase 1 only
**Scale/Scope**: Single user, unlimited tasks per session (memory bound)

## Constitution Check

| Rule | Status | Notes |
|------|--------|-------|
| Spec-Driven Development | PASS | Plan derived from approved spec.md |
| No feature invention | PASS | Only Phase 1 features included |
| Phase boundaries respected | PASS | No Phase 2+ concepts |
| Clean Architecture | PASS | Separation of concerns designed |
| Python standards | PASS | Type hints, structured code |
| No database/file storage | PASS | In-memory only |

## Project Structure

### Documentation (this feature)

```text
specs/1-phase1-todo/
├── plan.md              # This file
├── spec.md              # Feature specification
├── data-model.md        # Data structures and contracts
├── quickstart.md        # Running the application
└── tasks.md             # Implementation tasks (/sp.tasks output)
```

### Source Code (repository root)

```text
todo/
├── __init__.py
├── models/
│   └── __init__.py
│   └── task.py          # Task data model
├── services/
│   ├── __init__.py
│   └── task_service.py  # Task CRUD operations
├── cli/
│   ├── __init__.py
│   └── menu.py          # CLI interface, menu loop
└── main.py              # Application entry point

tests/
├── __init__.py
├── unit/
│   ├── __init__.py
│   ├── test_task_model.py
│   └── test_task_service.py
└── integration/
    └── __init__.py
    └── test_cli_flow.py
```

## Architecture Design

### 1. High-Level Application Structure

```
┌─────────────────────────────────────────────────────────────┐
│                     main.py (Entry Point)                   │
│  - Validates Python version                                 │
│  - Initializes TaskService                                  │
│  - Launches CLI menu loop                                   │
└─────────────────────────┬───────────────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────────┐
│                     cli/menu.py                             │
│  - Displays menu options                                    │
│  - Captures user input                                      │
│  - Routes to appropriate handlers                           │
│  - Handles input validation and errors                      │
└─────────────────────────┬───────────────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────────┐
│                  services/task_service.py                   │
│  - Manages in-memory task list                              │
│  - Implements CRUD operations                               │
│  - Generates unique task IDs                                │
│  - Validation logic                                         │
└─────────────────────────┬───────────────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────────┐
│                    models/task.py                           │
│  - Task dataclass with id, description, completed           │
│  - Validation methods                                       │
│  - String representation                                    │
└─────────────────────────────────────────────────────────────┘
```

### 2. In-Memory Data Structures

**Task Storage:**
```python
# In task_service.py
class TaskService:
    _tasks: list[Task] = []  # In-memory list
    _next_id: int = 1        # Sequential ID generator
```

**Task Model:**
```python
# In models/task.py
from dataclasses import dataclass
from typing import Optional

@dataclass(frozen=True)
class Task:
    id: int
    description: str
    completed: bool = False

    def __post_init__(self):
        # Validate description
        if not self.description or not self.description.strip():
            raise ValueError("Task description cannot be empty")
        if len(self.description) > 500:
            raise ValueError("Task description exceeds 500 characters")
```

### 3. Task Identification Strategy

**ID Generation:**
- Sequential integer IDs starting at 1
- Incremented after each task creation
- Never reused during session (even after deletion)
- Stored in `_next_id` counter in TaskService

```python
class TaskService:
    def _generate_id(self) -> int:
        """Generate next unique task ID."""
        current_id = self._next_id
        self._next_id += 1
        return current_id
```

### 4. CLI Control Flow

**Main Menu Loop:**
```
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Complete
6. Mark Incomplete
7. Exit

Enter your choice (1-7):
```

**Input Handling Pattern:**
```python
def _get_menu_choice(self, prompt: str = "Enter your choice: ") -> int:
    """Get and validate menu choice."""
    while True:
        try:
            choice = int(input(prompt).strip())
            if 1 <= choice <= 7:
                return choice
            print("Please enter a number between 1 and 7.")
        except ValueError:
            print("Please enter a valid number.")

def _get_task_id(self, prompt: str = "Enter task ID: ") -> Optional[int]:
    """Get and validate task ID input."""
    while True:
        try:
            task_id = int(input(prompt).strip())
            if task_id > 0:
                return task_id
            print("Please enter a positive number.")
        except ValueError:
            print("Please enter a valid number.")
```

### 5. Separation of Responsibilities

| Component | Responsibility | Dependencies |
|-----------|---------------|--------------|
| `models/task.py` | Task data model, validation | None (stdlib only) |
| `services/task_service.py` | CRUD operations, ID generation | Task model |
| `cli/menu.py` | User interaction, input handling | TaskService |
| `main.py` | Application bootstrap | TaskService, CLI |

**Dependency Direction:**
```
main.py → cli/menu.py → services/task_service.py → models/task.py
```

### 6. Error Handling Strategy

**Validation Errors (User Input):**
```python
class ValidationError(Exception):
    """Raised when user input fails validation."""
    pass

# In cli/menu.py
def _handle_validation_error(self, error: ValidationError) -> None:
    """Display user-friendly error message."""
    print(f"Error: {error}")
    print("Please try again.")
```

**Task Not Found Errors:**
```python
class TaskNotFoundError(Exception):
    """Raised when requested task does not exist."""
    pass

# In task_service.py
def get_task(self, task_id: int) -> Task:
    task = next((t for t in self._tasks if t.id == task_id), None)
    if task is None:
        raise TaskNotFoundError(f"Task with ID {task_id} not found.")
    return task
```

**Error Handling Flow:**
```
Input Received
     │
     ▼
Validate Format (numeric, positive)
     │
     ├─ Invalid format → Display error, prompt again
     │
     ▼
Lookup Task (by ID)
     │
     ├─ Not found → Display error, return to menu
     │
     ▼
Perform Operation
     │
     ├─ Validation error → Display error, prompt again
     │
     ▼
Display Result/Confirmation
```

## Key Decisions

| Decision | Rationale |
|----------|-----------|
| Single file per module | Simplicity for Phase 1; can refactor later |
| Dataclass for Task | Immutable, built-in validation, clean representation |
| List for storage | O(1) append, O(n) search (acceptable for <1000 tasks) |
| Sequential ID | Simple, predictable, meets spec requirement |
| Menu-driven CLI | Spec requires menu-based interaction |
| Input loop with validation | User-friendly, prevents crashes on bad input |

## Complexity Tracking

No constitution violations requiring justification.

## Next Steps

- Generate `data-model.md` with detailed contracts
- Generate `quickstart.md` with usage instructions
- Proceed to `/sp.tasks` for implementation task breakdown
