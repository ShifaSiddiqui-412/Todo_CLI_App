# Quickstart: Phase 1 Console Todo Application

**Feature**: `1-phase1-todo` | **Prerequisites**: Python 3.8+

## Running the Application

### From Source

```bash
cd path/to/Todo-app
python -m todo.main
```

### Expected Output

```
=== Todo Application ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Complete
6. Mark Incomplete
7. Exit

Enter your choice (1-7): _
```

## Usage Examples

### Adding Tasks

```
Enter your choice (1-7): 1
Enter task description: Buy milk
Task added successfully (ID: 1).

Enter your choice (1-7): 1
Enter task description: Finish report
Task added successfully (ID: 2).
```

### Viewing Tasks

```
Enter your choice (1-7): 2

ID | Status   | Description
───┼──────────┼────────────────────
1  | [ ]      | Buy milk
2  | [ ]      | Finish report
```

### Marking Task Complete

```
Enter your choice (1-7): 5
Enter task ID: 1
Task 1 marked as complete.
```

### Viewing Completed Tasks

```
Enter your choice (1-7): 2

ID | Status   | Description
───┼──────────┼────────────────────
1  | [X]      | Buy milk
2  | [ ]      | Finish report
```

### Updating a Task

```
Enter your choice (1-7): 3
Enter task ID: 2
Enter new description: Finish quarterly report
Task 2 updated.
```

### Deleting a Task

```
Enter your choice (1-7): 4
Enter task ID: 1
Task 1 deleted.
```

### Exiting

```
Enter your choice (1-7): 7
Goodbye!
```

## Error Handling Examples

### Invalid Menu Choice

```
Enter your choice (1-7): 9
Please enter a number between 1 and 7.
```

### Non-existent Task ID

```
Enter your choice (1-7): 5
Enter task ID: 999
Task with ID 999 not found.
```

### Empty Task List

```
Enter your choice (1-7): 2

No tasks yet. Add a task to get started.
```

### Empty Description

```
Enter your choice (1-7): 1
Enter task description:
Task description cannot be empty.
```

## Project Structure

```
todo/
├── __init__.py
├── main.py              # Entry point
├── models/
│   ├── __init__.py
│   └── task.py          # Task dataclass
├── services/
│   ├── __init__.py
│   └── task_service.py  # CRUD operations
└── cli/
    ├── __init__.py
    └── menu.py          # CLI interface

tests/
├── unit/
│   ├── test_task_model.py
│   └── test_task_service.py
└── integration/
    └── test_cli_flow.py
```

## Development

### Running Tests

```bash
cd path/to/Todo-app
python -m pytest tests/
```

### Adding New Tasks (Implementation)

See [tasks.md](./tasks.md) for detailed implementation steps.
