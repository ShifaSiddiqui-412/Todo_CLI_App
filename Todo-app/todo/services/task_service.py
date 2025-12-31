"""Task service for managing in-memory todo tasks.

This module provides the TaskService class which handles all CRUD operations
for tasks stored in memory.
"""

from typing import List

from todo.models.task import Task


class TaskNotFoundError(Exception):
    """Raised when a task ID is not found in the task list."""

    def __init__(self, task_id: int) -> None:
        """Initialize the exception with the task ID.

        Args:
            task_id: The ID of the task that was not found.
        """
        self.task_id = task_id
        super().__init__(f"Task with ID {task_id} not found.")


class TaskService:
    """Manages an in-memory collection of tasks.

    This service provides CRUD operations for tasks. All tasks are stored
    in memory and lost when the application exits.

    Attributes:
        _tasks: Internal list storing all tasks.
        _next_id: Counter for generating unique task IDs.
    """

    def __init__(self) -> None:
        """Initialize the TaskService with an empty task list."""
        self._tasks: List[Task] = []
        self._next_id: int = 1

    def _generate_id(self) -> int:
        """Generate a unique sequential task ID.

        Returns:
            A unique positive integer ID, starting from 1 and incrementing with each task.
        """
        current_id = self._next_id
        self._next_id += 1
        return current_id

    def add_task(self, description: str) -> Task:
        """Create and store a new task.

        Args:
            description: The task description (non-empty, max 500 characters).

        Returns:
            The newly created Task instance.

        Raises:
            ValueError: If description is empty, whitespace-only, or exceeds 500 characters.
        """
        task_id = self._generate_id()
        task = Task(id=task_id, description=description, completed=False)
        self._tasks.append(task)
        return task

    def get_all_tasks(self) -> List[Task]:
        """Return all tasks in creation order.

        Returns:
            A list of all tasks, ordered by creation (ID order).
        """
        return list(self._tasks)

    def get_task(self, task_id: int) -> Task:
        """Retrieve a task by its ID.

        Args:
            task_id: The ID of the task to retrieve.

        Returns:
            The Task with the specified ID.

        Raises:
            TaskNotFoundError: If no task with the given ID exists.
        """
        task = next((t for t in self._tasks if t.id == task_id), None)
        if task is None:
            raise TaskNotFoundError(task_id)
        return task

    def update_task(self, task_id: int, new_description: str) -> Task:
        """Update a task's description.

        Args:
            task_id: The ID of the task to update.
            new_description: The new description for the task.

        Returns:
            The updated Task instance.

        Raises:
            TaskNotFoundError: If no task with the given ID exists.
            ValueError: If new_description is empty, whitespace-only, or exceeds 500 characters.
        """
        task = self.get_task(task_id)
        updated_task = task.update_description(new_description)
        # Replace the old task with the updated one
        index = self._tasks.index(task)
        self._tasks[index] = updated_task
        return updated_task

    def delete_task(self, task_id: int) -> None:
        """Delete a task from the task list.

        Args:
            task_id: The ID of the task to delete.

        Raises:
            TaskNotFoundError: If no task with the given ID exists.
        """
        task = self.get_task(task_id)
        self._tasks.remove(task)

    def mark_complete(self, task_id: int) -> Task:
        """Mark a task as complete.

        Args:
            task_id: The ID of the task to mark complete.

        Returns:
            The updated Task instance with completed=True.

        Raises:
            TaskNotFoundError: If no task with the given ID exists.
        """
        task = self.get_task(task_id)
        updated_task = task.mark_complete()
        # Replace the old task with the updated one
        index = self._tasks.index(task)
        self._tasks[index] = updated_task
        return updated_task

    def mark_incomplete(self, task_id: int) -> Task:
        """Mark a task as incomplete.

        Args:
            task_id: The ID of the task to mark incomplete.

        Returns:
            The updated Task instance with completed=False.

        Raises:
            TaskNotFoundError: If no task with the given ID exists.
        """
        task = self.get_task(task_id)
        updated_task = task.mark_incomplete()
        # Replace the old task with the updated one
        index = self._tasks.index(task)
        self._tasks[index] = updated_task
        return updated_task
