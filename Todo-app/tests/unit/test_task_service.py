"""Unit tests for the TaskService."""

import pytest

from todo.models.task import Task
from todo.services.task_service import TaskService, TaskNotFoundError


class TestTaskServiceInitialization:
    """Tests for TaskService initialization."""

    def test_service_starts_empty(self) -> None:
        """Test that a new TaskService starts with no tasks."""
        service = TaskService()
        assert service.get_all_tasks() == []

    def test_first_task_gets_id_1(self) -> None:
        """Test that the first task created gets ID 1."""
        service = TaskService()
        task = service.add_task("First task")
        assert task.id == 1

    def test_ids_are_sequential(self) -> None:
        """Test that task IDs are assigned sequentially."""
        service = TaskService()
        task1 = service.add_task("Task 1")
        task2 = service.add_task("Task 2")
        task3 = service.add_task("Task 3")
        assert task1.id == 1
        assert task2.id == 2
        assert task3.id == 3

    def test_id_not_reused_after_delete(self) -> None:
        """Test that deleted task IDs are not reused."""
        service = TaskService()
        task1 = service.add_task("Task 1")
        task2 = service.add_task("Task 2")
        assert task1.id == 1
        assert task2.id == 2
        service.delete_task(1)
        task3 = service.add_task("Task 3")
        assert task3.id == 3  # Not 1


class TestTaskServiceAddTask:
    """Tests for TaskService.add_task method."""

    def test_add_task_returns_task(self) -> None:
        """Test that add_task returns a Task instance."""
        service = TaskService()
        task = service.add_task("Buy milk")
        assert isinstance(task, Task)

    def test_add_task_stores_task(self) -> None:
        """Test that add_task stores the task."""
        service = TaskService()
        service.add_task("Buy milk")
        tasks = service.get_all_tasks()
        assert len(tasks) == 1
        assert tasks[0].description == "Buy milk"

    def test_add_multiple_tasks(self) -> None:
        """Test adding multiple tasks."""
        service = TaskService()
        service.add_task("Task 1")
        service.add_task("Task 2")
        service.add_task("Task 3")
        assert len(service.get_all_tasks()) == 3

    def test_add_task_default_completed_false(self) -> None:
        """Test that new tasks default to incomplete."""
        service = TaskService()
        task = service.add_task("Buy milk")
        assert task.completed is False

    def test_add_task_empty_description_raises_error(self) -> None:
        """Test that adding a task with empty description raises ValueError."""
        service = TaskService()
        with pytest.raises(ValueError, match="Task description cannot be empty"):
            service.add_task("")


class TestTaskServiceGetAllTasks:
    """Tests for TaskService.get_all_tasks method."""

    def test_get_empty_list(self) -> None:
        """Test getting tasks from an empty service."""
        service = TaskService()
        assert service.get_all_tasks() == []

    def test_get_single_task(self) -> None:
        """Test getting a single task."""
        service = TaskService()
        service.add_task("Buy milk")
        tasks = service.get_all_tasks()
        assert len(tasks) == 1
        assert tasks[0].description == "Buy milk"

    def test_get_tasks_in_creation_order(self) -> None:
        """Test that tasks are returned in creation order."""
        service = TaskService()
        service.add_task("First")
        service.add_task("Second")
        service.add_task("Third")
        tasks = service.get_all_tasks()
        assert tasks[0].description == "First"
        assert tasks[1].description == "Second"
        assert tasks[2].description == "Third"

    def test_get_tasks_returns_copy(self) -> None:
        """Test that get_all_tasks returns a copy, not the internal list."""
        service = TaskService()
        service.add_task("Buy milk")
        tasks = service.get_all_tasks()
        tasks.append(Task(id=99, description="Extra"))  # Modify the returned list
        assert len(service.get_all_tasks()) == 1  # Internal list unchanged


class TestTaskServiceGetTask:
    """Tests for TaskService.get_task method."""

    def test_get_existing_task(self) -> None:
        """Test getting an existing task by ID."""
        service = TaskService()
        service.add_task("Task 1")
        service.add_task("Task 2")
        task = service.get_task(1)
        assert task.description == "Task 1"

    def test_get_nonexistent_task_raises_error(self) -> None:
        """Test that getting a non-existent task raises TaskNotFoundError."""
        service = TaskService()
        with pytest.raises(TaskNotFoundError):
            service.get_task(1)

    def test_get_task_after_deletion_raises_error(self) -> None:
        """Test that getting a deleted task raises TaskNotFoundError."""
        service = TaskService()
        service.add_task("Task 1")
        service.delete_task(1)
        with pytest.raises(TaskNotFoundError):
            service.get_task(1)


class TestTaskServiceUpdateTask:
    """Tests for TaskService.update_task method."""

    def test_update_task_description(self) -> None:
        """Test updating a task's description."""
        service = TaskService()
        service.add_task("Old description")
        updated = service.update_task(1, "New description")
        assert updated.description == "New description"

    def test_update_preserves_id(self) -> None:
        """Test that updating preserves the task ID."""
        service = TaskService()
        service.add_task("Description")
        updated = service.update_task(1, "New description")
        assert updated.id == 1

    def test_update_preserves_completion_status(self) -> None:
        """Test that updating preserves the completion status."""
        service = TaskService()
        service.add_task("Task")
        service.mark_complete(1)  # Mark as complete
        updated = service.update_task(1, "New description")
        assert updated.completed is True

    def test_update_nonexistent_task_raises_error(self) -> None:
        """Test that updating a non-existent task raises TaskNotFoundError."""
        service = TaskService()
        with pytest.raises(TaskNotFoundError):
            service.update_task(1, "New description")

    def test_update_empty_description_raises_error(self) -> None:
        """Test that updating with empty description raises ValueError."""
        service = TaskService()
        service.add_task("Task")
        with pytest.raises(ValueError, match="Task description cannot be empty"):
            service.update_task(1, "")


class TestTaskServiceDeleteTask:
    """Tests for TaskService.delete_task method."""

    def test_delete_task(self) -> None:
        """Test deleting a task."""
        service = TaskService()
        service.add_task("Task 1")
        service.add_task("Task 2")
        service.delete_task(1)
        assert len(service.get_all_tasks()) == 1
        assert service.get_all_tasks()[0].description == "Task 2"

    def test_delete_nonexistent_task_raises_error(self) -> None:
        """Test that deleting a non-existent task raises TaskNotFoundError."""
        service = TaskService()
        with pytest.raises(TaskNotFoundError):
            service.delete_task(1)

    def test_delete_preserves_remaining_ids(self) -> None:
        """Test that deleting a task doesn't renumber remaining tasks."""
        service = TaskService()
        service.add_task("Task 1")
        service.add_task("Task 2")
        service.add_task("Task 3")
        service.delete_task(2)
        tasks = service.get_all_tasks()
        assert len(tasks) == 2
        assert tasks[0].id == 1
        assert tasks[1].id == 3

    def test_delete_all_tasks(self) -> None:
        """Test deleting all tasks."""
        service = TaskService()
        service.add_task("Task 1")
        service.add_task("Task 2")
        service.delete_task(1)
        service.delete_task(2)
        assert service.get_all_tasks() == []


class TestTaskServiceMarkComplete:
    """Tests for TaskService.mark_complete method."""

    def test_mark_incomplete_task_complete(self) -> None:
        """Test marking an incomplete task as complete."""
        service = TaskService()
        service.add_task("Task")
        updated = service.mark_complete(1)
        assert updated.completed is True

    def test_mark_complete_returns_updated_task(self) -> None:
        """Test that mark_complete returns the updated task."""
        service = TaskService()
        service.add_task("Task")
        updated = service.mark_complete(1)
        assert updated.id == 1
        assert updated.description == "Task"

    def test_mark_already_complete_task(self) -> None:
        """Test marking an already complete task as complete (idempotent)."""
        service = TaskService()
        service.add_task("Task")
        service.mark_complete(1)
        updated = service.mark_complete(1)
        assert updated.completed is True

    def test_mark_complete_nonexistent_task_raises_error(self) -> None:
        """Test that marking a non-existent task raises TaskNotFoundError."""
        service = TaskService()
        with pytest.raises(TaskNotFoundError):
            service.mark_complete(1)


class TestTaskServiceMarkIncomplete:
    """Tests for TaskService.mark_incomplete method."""

    def test_mark_complete_task_incomplete(self) -> None:
        """Test marking a complete task as incomplete."""
        service = TaskService()
        service.add_task("Task")
        service.mark_complete(1)
        updated = service.mark_incomplete(1)
        assert updated.completed is False

    def test_mark_incomplete_returns_updated_task(self) -> None:
        """Test that mark_incomplete returns the updated task."""
        service = TaskService()
        service.add_task("Task")
        service.mark_complete(1)
        updated = service.mark_incomplete(1)
        assert updated.id == 1
        assert updated.description == "Task"

    def test_mark_already_incomplete_task(self) -> None:
        """Test marking an already incomplete task as incomplete (idempotent)."""
        service = TaskService()
        service.add_task("Task")
        updated = service.mark_incomplete(1)
        assert updated.completed is False

    def test_mark_incomplete_nonexistent_task_raises_error(self) -> None:
        """Test that marking a non-existent task raises TaskNotFoundError."""
        service = TaskService()
        with pytest.raises(TaskNotFoundError):
            service.mark_incomplete(1)


class TestTaskServiceIntegration:
    """Integration tests for TaskService."""

    def test_full_crud_cycle(self) -> None:
        """Test a complete CRUD cycle."""
        service = TaskService()

        # Create
        task1 = service.add_task("Buy milk")
        task2 = service.add_task("Finish report")
        assert len(service.get_all_tasks()) == 2

        # Read
        assert service.get_task(1).description == "Buy milk"
        assert service.get_task(2).description == "Finish report"

        # Update
        updated = service.update_task(1, "Buy organic milk")
        assert service.get_task(1).description == "Buy organic milk"

        # Delete
        service.delete_task(1)
        assert len(service.get_all_tasks()) == 1
        with pytest.raises(TaskNotFoundError):
            service.get_task(1)

    def test_mark_complete_incomplete_cycle(self) -> None:
        """Test marking tasks complete and incomplete."""
        service = TaskService()
        service.add_task("Task")

        # Mark complete
        task = service.mark_complete(1)
        assert task.completed is True
        assert service.get_task(1).completed is True

        # Mark incomplete
        task = service.mark_incomplete(1)
        assert task.completed is False
        assert service.get_task(1).completed is False
