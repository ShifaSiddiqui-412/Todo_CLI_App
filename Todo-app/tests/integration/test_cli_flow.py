"""Integration tests for the CLI workflow.

These tests verify complete user journeys through the application.
"""

import pytest
from unittest.mock import patch, MagicMock

from todo.services.task_service import TaskService
from todo.cli.menu import TodoCLI


class TestCLIAddTask:
    """Integration tests for the Add Task workflow."""

    def test_add_single_task(self) -> None:
        """Test adding a single task."""
        service = TaskService()
        cli = TodoCLI(service)

        with patch("builtins.input", return_value="Buy milk"):
            cli.handle_add_task()

        tasks = service.get_all_tasks()
        assert len(tasks) == 1
        assert tasks[0].description == "Buy milk"
        assert tasks[0].completed is False

    def test_add_multiple_tasks(self) -> None:
        """Test adding multiple tasks."""
        service = TaskService()
        cli = TodoCLI(service)

        with patch("builtins.input", side_effect=["Task 1", "Task 2", "Task 3"]):
            cli.handle_add_task()
            cli.handle_add_task()
            cli.handle_add_task()

        tasks = service.get_all_tasks()
        assert len(tasks) == 3
        assert tasks[0].description == "Task 1"
        assert tasks[1].description == "Task 2"
        assert tasks[2].description == "Task 3"

    def test_add_task_rejects_empty_description(self) -> None:
        """Test that empty descriptions are rejected."""
        service = TaskService()
        cli = TodoCLI(service)

        # First input is empty (rejected), second is valid
        with patch("builtins.input", side_effect=["", "Valid task"]):
            cli.handle_add_task()

        # Only one valid task should be added
        assert len(service.get_all_tasks()) == 1


class TestCLIViewTasks:
    """Integration tests for the View Tasks workflow."""

    def test_view_empty_list(self, capsys) -> None:
        """Test viewing an empty task list."""
        service = TaskService()
        cli = TodoCLI(service)

        cli.handle_view_tasks()
        captured = capsys.readouterr()
        assert "No tasks yet" in captured.out

    def test_view_single_task(self, capsys) -> None:
        """Test viewing a single task."""
        service = TaskService()
        service.add_task("Buy milk")
        cli = TodoCLI(service)

        cli.handle_view_tasks()
        captured = capsys.readouterr()
        assert "Buy milk" in captured.out
        assert "[ ]" in captured.out  # Incomplete status

    def test_view_multiple_tasks(self, capsys) -> None:
        """Test viewing multiple tasks."""
        service = TaskService()
        service.add_task("Task 1")
        service.add_task("Task 2")
        service.mark_complete(1)
        cli = TodoCLI(service)

        cli.handle_view_tasks()
        captured = capsys.readouterr()
        assert "Task 1" in captured.out
        assert "Task 2" in captured.out
        assert "[X]" in captured.out  # Task 1 is complete
        assert "[ ]" in captured.out  # Task 2 is incomplete


class TestCLIUpdateTask:
    """Integration tests for the Update Task workflow."""

    def test_update_task_description(self) -> None:
        """Test updating a task's description."""
        service = TaskService()
        service.add_task("Old description")
        cli = TodoCLI(service)

        # Enter ID 1, then new description
        with patch("builtins.input", side_effect=["1", "New description"]):
            cli.handle_update_task()

        assert service.get_task(1).description == "New description"

    def test_update_nonexistent_task(self, capsys) -> None:
        """Test updating a non-existent task shows error."""
        service = TaskService()
        cli = TodoCLI(service)

        with patch("builtins.input", return_value="999"):
            cli.handle_update_task()

        captured = capsys.readouterr()
        assert "not found" in captured.out

    def test_update_rejects_empty_description(self) -> None:
        """Test that empty descriptions are rejected during update."""
        service = TaskService()
        service.add_task("Task")
        cli = TodoCLI(service)

        # First description empty (rejected), second is valid
        with patch("builtins.input", side_effect=["1", "", "Valid description"]):
            cli.handle_update_task()

        assert service.get_task(1).description == "Valid description"


class TestCLIDeleteTask:
    """Integration tests for the Delete Task workflow."""

    def test_delete_task(self) -> None:
        """Test deleting a task."""
        service = TaskService()
        service.add_task("Task to delete")
        cli = TodoCLI(service)

        with patch("builtins.input", return_value="1"):
            cli.handle_delete_task()

        assert len(service.get_all_tasks()) == 0

    def test_delete_nonexistent_task(self, capsys) -> None:
        """Test deleting a non-existent task shows error."""
        service = TaskService()
        cli = TodoCLI(service)

        with patch("builtins.input", return_value="999"):
            cli.handle_delete_task()

        captured = capsys.readouterr()
        assert "not found" in captured.out

    def test_delete_preserves_remaining_tasks(self) -> None:
        """Test that deleting a task preserves remaining tasks."""
        service = TaskService()
        service.add_task("Task 1")
        service.add_task("Task 2")
        cli = TodoCLI(service)

        with patch("builtins.input", return_value="1"):
            cli.handle_delete_task()

        tasks = service.get_all_tasks()
        assert len(tasks) == 1
        assert tasks[0].id == 2
        assert tasks[0].description == "Task 2"


class TestCLIMarkComplete:
    """Integration tests for the Mark Complete workflow."""

    def test_mark_task_complete(self) -> None:
        """Test marking a task as complete."""
        service = TaskService()
        service.add_task("Task")
        cli = TodoCLI(service)

        with patch("builtins.input", return_value="1"):
            cli.handle_mark_complete()

        assert service.get_task(1).completed is True

    def test_mark_complete_nonexistent_task(self, capsys) -> None:
        """Test marking a non-existent task shows error."""
        service = TaskService()
        cli = TodoCLI(service)

        with patch("builtins.input", return_value="999"):
            cli.handle_mark_complete()

        captured = capsys.readouterr()
        assert "not found" in captured.out


class TestCLIMarkIncomplete:
    """Integration tests for the Mark Incomplete workflow."""

    def test_mark_task_incomplete(self) -> None:
        """Test marking a task as incomplete."""
        service = TaskService()
        service.add_task("Task")
        service.mark_complete(1)
        cli = TodoCLI(service)

        with patch("builtins.input", return_value="1"):
            cli.handle_mark_incomplete()

        assert service.get_task(1).completed is False

    def test_mark_incomplete_nonexistent_task(self, capsys) -> None:
        """Test marking a non-existent task shows error."""
        service = TaskService()
        cli = TodoCLI(service)

        with patch("builtins.input", return_value="999"):
            cli.handle_mark_incomplete()

        captured = capsys.readouterr()
        assert "not found" in captured.out


class TestCLIMenuInputValidation:
    """Integration tests for CLI input validation."""

    def test_get_menu_choice_rejects_non_numeric(self, capsys) -> None:
        """Test that non-numeric menu input is rejected."""
        service = TaskService()
        cli = TodoCLI(service)

        # First input invalid, second is valid (7 = exit)
        with patch("builtins.input", side_effect=["abc", "7"]):
            cli._get_menu_choice()

        captured = capsys.readouterr()
        assert "valid number" in captured.out

    def test_get_menu_choice_rejects_out_of_range(self, capsys) -> None:
        """Test that out-of-range menu input is rejected."""
        service = TaskService()
        cli = TodoCLI(service)

        # First input out of range, second is valid
        with patch("builtins.input", side_effect=["10", "7"]):
            cli._get_menu_choice()

        captured = capsys.readouterr()
        assert "between 1 and 7" in captured.out

    def test_get_task_id_rejects_non_numeric(self, capsys) -> None:
        """Test that non-numeric task ID is rejected."""
        service = TaskService()
        cli = TodoCLI(service)

        with patch("builtins.input", side_effect=["abc", "7"]):
            cli._get_task_id()

        captured = capsys.readouterr()
        assert "valid number" in captured.out

    def test_get_task_id_rejects_negative(self, capsys) -> None:
        """Test that negative task ID is rejected."""
        service = TaskService()
        cli = TodoCLI(service)

        with patch("builtins.input", side_effect=["-1", "7"]):
            cli._get_task_id()

        captured = capsys.readouterr()
        assert "positive" in captured.out


class TestFullUserJourneys:
    """Integration tests for complete user journeys."""

    def test_complete_workflow(self) -> None:
        """Test a complete user workflow: add, view, update, mark complete, delete."""
        service = TaskService()
        cli = TodoCLI(service)

        # Add tasks
        with patch("builtins.input", side_effect=["Buy milk", "Finish report"]):
            cli.handle_add_task()
            cli.handle_add_task()

        assert len(service.get_all_tasks()) == 2

        # Mark first task complete
        with patch("builtins.input", return_value="1"):
            cli.handle_mark_complete()

        assert service.get_task(1).completed is True

        # Update second task
        with patch("builtins.input", side_effect=["2", "Finish quarterly report"]):
            cli.handle_update_task()

        assert service.get_task(2).description == "Finish quarterly report"

        # Delete first task
        with patch("builtins.input", return_value="1"):
            cli.handle_delete_task()

        assert len(service.get_all_tasks()) == 1
        remaining_task = service.get_all_tasks()[0]
        assert remaining_task.id == 2
        assert remaining_task.description == "Finish quarterly report"
        assert remaining_task.completed is False

    def test_mark_complete_then_incomplete(self) -> None:
        """Test marking a task complete, then incomplete."""
        service = TaskService()
        service.add_task("Task")
        cli = TodoCLI(service)

        # Mark complete
        with patch("builtins.input", return_value="1"):
            cli.handle_mark_complete()

        assert service.get_task(1).completed is True

        # Mark incomplete
        with patch("builtins.input", return_value="1"):
            cli.handle_mark_incomplete()

        assert service.get_task(1).completed is False
