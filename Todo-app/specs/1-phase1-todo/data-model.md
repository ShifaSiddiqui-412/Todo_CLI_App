# Data Model: Phase 1 - Console Todo Application

**Feature**: `1-phase1-todo` | **Derived from**: [plan.md](./plan.md)

## Task Entity

### Overview

The `Task` entity represents a single todo item in the system. It is the core data model for Phase 1.

### Attributes

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| `id` | `int` | Positive, unique, sequential | Unique identifier for the task session |
| `description` | `str` | Non-empty, max 500 chars | The task content |
| `completed` | `bool` | Default: `False` | Completion status flag |

### Python Model

```python
# todo/models/task.py
from dataclasses import dataclass

@dataclass(frozen=True)
class Task:
    """Represents a single todo task."""
    id: int
    description: str
    completed: bool = False

    def __post_init__(self):
        """Validate task after initialization."""
        if not self.description or not self.description.strip():
            raise ValueError("Task description cannot be empty")
        if len(self.description) > 500:
            raise ValueError("Task description exceeds 500 characters")

    def mark_complete(self) -> "Task":
        """Return a new Task with completed=True."""
        return Task(id=self.id, description=self.description, completed=True)

    def mark_incomplete(self) -> "Task":
        """Return a new Task with completed=False."""
        return Task(id=self.id, description=self.description, completed=False)

    def update_description(self, new_description: str) -> "Task":
        """Return a new Task with updated description."""
        return Task(id=self.id, description=new_description, completed=self.completed)
```

### State Transitions

```
Incomplete Task ────────────────── Complete ───────────────► Complete Task
        ▲                                                    │
        │                                                    │
        └───────────────── Incomplete ◄─────────────────────┘
                          (toggle)
```

## TaskService (In-Memory Repository)

### Overview

The `TaskService` class manages the collection of tasks in memory and provides CRUD operations.

### Data Structure

```python
# todo/services/task_service.py
from typing import List, Optional
from todo.models.task import Task

class TaskNotFoundError(Exception):
    """Raised when a task ID is not found."""
    pass

class TaskService:
    """Manages in-memory task collection."""
    _tasks: List[Task] = []
    _next_id: int = 1

    # CRUD Operations
    def add_task(self, description: str) -> Task:
        """Create and store a new task."""

    def get_all_tasks(self) -> List[Task]:
        """Return all tasks in creation order."""

    def get_task(self, task_id: int) -> Task:
        """Retrieve a task by ID."""

    def update_task(self, task_id: int, new_description: str) -> Task:
        """Update a task's description."""

    def delete_task(self, task_id: int) -> None:
        """Remove a task from the collection."""

    def mark_complete(self, task_id: int) -> Task:
        """Mark a task as complete."""

    def mark_incomplete(self, task_id: int) -> Task:
        """Mark a task as incomplete."""
```

### Operation Contracts

#### add_task(description: str) -> Task

| Aspect | Contract |
|--------|----------|
| Precondition | `description` is non-empty, max 500 chars |
| Postcondition | Task added to `_tasks`, ID assigned, `_next_id` incremented |
| Returns | New `Task` instance |
| Raises | `ValueError` if description invalid |

#### get_task(task_id: int) -> Task

| Aspect | Contract |
|--------|----------|
| Precondition | `task_id` is positive integer |
| Postcondition | None |
| Returns | `Task` with matching ID |
| Raises | `TaskNotFoundError` if not found |

#### delete_task(task_id: int) -> None

| Aspect | Contract |
|--------|----------|
| Precondition | `task_id` is positive integer |
| Postcondition | Task removed from `_tasks` |
| Returns | `None` |
| Raises | `TaskNotFoundError` if not found |

#### mark_complete(task_id: int) -> Task

| Aspect | Contract |
|--------|----------|
| Precondition | `task_id` exists |
| Postcondition | Task's `completed` set to `True` |
| Returns | Updated `Task` |
| Raises | `TaskNotFoundError` if not found |

### Storage Characteristics

| Metric | Value |
|--------|-------|
| Storage Type | Python list (`List[Task]`) |
| Persistence | None (session-only) |
| ID Reuse | Never (sequential, never recycled) |
| Task Order | Creation order (FIFO) |
| Memory Bound | Yes (Python memory limit) |

## CLI Menu Contracts

### Main Menu Options

| Option | Action | Input Required |
|--------|--------|----------------|
| 1 | Add Task | Task description (string) |
| 2 | View Tasks | None |
| 3 | Update Task | Task ID, new description |
| 4 | Delete Task | Task ID |
| 5 | Mark Complete | Task ID |
| 6 | Mark Incomplete | Task ID |
| 7 | Exit | None |

### User Input Contracts

#### Menu Choice Input

```
Format: Integer (1-7)
Validation: Range check
Error: "Please enter a number between 1 and 7."
```

#### Task ID Input

```
Format: Positive integer
Validation: > 0, exists in task list
Error (format): "Please enter a valid number."
Error (not found): "Task with ID {id} not found."
```

#### Task Description Input

```
Format: String
Validation: Non-empty, max 500 chars
Error (empty): "Task description cannot be empty."
Error (too long): "Task description exceeds 500 characters."
```

### Output Contracts

#### Task List Display Format

```
ID | Status   | Description
───┼──────────┼────────────────────
1  | [ ]      | Buy milk
2  | [X]      | Finish report
```

Legend: `[ ]` = Incomplete, `[X]` = Complete

#### Confirmation Messages

| Operation | Message |
|-----------|---------|
| Task added | "Task added successfully (ID: {id})." |
| Task updated | "Task {id} updated." |
| Task deleted | "Task {id} deleted." |
| Marked complete | "Task {id} marked as complete." |
| Marked incomplete | "Task {id} marked as incomplete." |

#### Error Messages

| Scenario | Message |
|----------|---------|
| Empty task list | "No tasks yet. Add a task to get started." |
| Task not found | "Task with ID {id} not found." |
| Invalid ID format | "Please enter a valid number." |
| Invalid menu choice | "Please enter a number between 1 and 7." |
| Empty description | "Task description cannot be empty." |
| Description too long | "Task description exceeds 500 characters."
