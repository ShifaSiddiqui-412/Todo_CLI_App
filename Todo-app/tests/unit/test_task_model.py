"""Unit tests for the Task model."""

import pytest

from todo.models.task import Task, MAX_DESCRIPTION_LENGTH


class TestTaskCreation:
    """Tests for Task initialization and validation."""

    def test_create_task_with_minimal_fields(self) -> None:
        """Test creating a task with only required fields."""
        task = Task(id=1, description="Buy milk")
        assert task.id == 1
        assert task.description == "Buy milk"
        assert task.completed is False

    def test_create_task_with_all_fields(self) -> None:
        """Test creating a task with all fields."""
        task = Task(id=1, description="Buy milk", completed=True)
        assert task.id == 1
        assert task.description == "Buy milk"
        assert task.completed is True

    def test_create_task_with_completed_false(self) -> None:
        """Test creating a task with completed=False explicitly."""
        task = Task(id=1, description="Buy milk", completed=False)
        assert task.completed is False

    def test_create_task_empty_description_raises_error(self) -> None:
        """Test that empty description raises ValueError."""
        with pytest.raises(ValueError, match="Task description cannot be empty"):
            Task(id=1, description="")

    def test_create_task_whitespace_only_description_raises_error(self) -> None:
        """Test that whitespace-only description raises ValueError."""
        with pytest.raises(ValueError, match="Task description cannot be empty"):
            Task(id=1, description="   ")

    def test_create_task_too_long_description_raises_error(self) -> None:
        """Test that description exceeding max length raises ValueError."""
        long_description = "x" * (MAX_DESCRIPTION_LENGTH + 1)
        with pytest.raises(ValueError, match="Task description exceeds 500 characters"):
            Task(id=1, description=long_description)

    def test_create_task_max_length_description_is_valid(self) -> None:
        """Test that description at max length is valid."""
        valid_description = "x" * MAX_DESCRIPTION_LENGTH
        task = Task(id=1, description=valid_description)
        assert len(task.description) == MAX_DESCRIPTION_LENGTH


class TestTaskStateTransitions:
    """Tests for Task state transition methods."""

    def test_mark_complete_returns_new_task(self) -> None:
        """Test that mark_complete returns a new Task with completed=True."""
        task = Task(id=1, description="Buy milk", completed=False)
        completed_task = task.mark_complete()
        assert completed_task.id == task.id
        assert completed_task.description == task.description
        assert completed_task.completed is True
        # Original task should be unchanged (immutability)
        assert task.completed is False

    def test_mark_incomplete_returns_new_task(self) -> None:
        """Test that mark_incomplete returns a new Task with completed=False."""
        task = Task(id=1, description="Buy milk", completed=True)
        incomplete_task = task.mark_incomplete()
        assert incomplete_task.id == task.id
        assert incomplete_task.description == task.description
        assert incomplete_task.completed is False
        # Original task should be unchanged
        assert task.completed is True

    def test_update_description_returns_new_task(self) -> None:
        """Test that update_description returns a new Task with new description."""
        task = Task(id=1, description="Buy milk", completed=True)
        updated_task = task.update_description("Buy organic milk")
        assert updated_task.id == task.id
        assert updated_task.description == "Buy organic milk"
        assert updated_task.completed == task.completed
        # Original task should be unchanged
        assert task.description == "Buy milk"

    def test_update_description_preserves_completion_status(self) -> None:
        """Test that update preserves the completion status."""
        task_complete = Task(id=1, description="Buy milk", completed=True)
        updated_complete = task_complete.update_description("New description")
        assert updated_complete.completed is True

        task_incomplete = Task(id=2, description="Buy milk", completed=False)
        updated_incomplete = task_incomplete.update_description("New description")
        assert updated_incomplete.completed is False

    def test_update_description_empty_raises_error(self) -> None:
        """Test that updating with empty description raises ValueError."""
        task = Task(id=1, description="Buy milk")
        with pytest.raises(ValueError, match="Task description cannot be empty"):
            task.update_description("")

    def test_update_description_too_long_raises_error(self) -> None:
        """Test that updating with too-long description raises ValueError."""
        task = Task(id=1, description="Buy milk")
        long_description = "x" * (MAX_DESCRIPTION_LENGTH + 1)
        with pytest.raises(ValueError, match="Task description exceeds 500 characters"):
            task.update_description(long_description)


class TestTaskImmutability:
    """Tests to verify Task dataclass immutability."""

    def test_task_is_frozen(self) -> None:
        """Test that Task instances are immutable (frozen=True)."""
        task = Task(id=1, description="Buy milk")
        with pytest.raises(Exception):
            task.id = 2

    def test_mark_complete_does_not_modify_original(self) -> None:
        """Test that mark_complete does not modify the original task."""
        task = Task(id=1, description="Buy milk", completed=False)
        completed_task = task.mark_complete()
        assert task.completed is False
        assert completed_task.completed is True

    def test_mark_incomplete_does_not_modify_original(self) -> None:
        """Test that mark_incomplete does not modify the original task."""
        task = Task(id=1, description="Buy milk", completed=True)
        incomplete_task = task.mark_incomplete()
        assert task.completed is True
        assert incomplete_task.completed is False


class TestTaskRepresentation:
    """Tests for Task string representations."""

    def test_task_repr(self) -> None:
        """Test the string representation of Task."""
        task = Task(id=1, description="Buy milk", completed=False)
        repr_str = repr(task)
        assert "Task" in repr_str
        assert "id=1" in repr_str
        assert "description='Buy milk'" in repr_str
        assert "completed=False" in repr_str
