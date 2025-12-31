"""Task data model for the Todo application."""

from dataclasses import dataclass

# Maximum allowed description length per spec
MAX_DESCRIPTION_LENGTH = 500


@dataclass(frozen=True)
class Task:
    """Represents a single todo task.

    Attributes:
        id: Unique positive integer identifier for the task session
        description: The task content (non-empty, max 500 characters)
        completed: Boolean flag indicating task completion status
    """
    id: int
    description: str
    completed: bool = False

    def __post_init__(self) -> None:
        """Validate task after initialization.

        Raises:
            ValueError: If description is empty, whitespace-only, or exceeds 500 characters.
        """
        if not self.description or not self.description.strip():
            raise ValueError("Task description cannot be empty")
        if len(self.description) > MAX_DESCRIPTION_LENGTH:
            raise ValueError("Task description exceeds 500 characters")

    def mark_complete(self) -> "Task":
        """Return a new Task with completed=True.

        Returns:
            A new Task instance with the same id and description, but completed=True.
        """
        return Task(id=self.id, description=self.description, completed=True)

    def mark_incomplete(self) -> "Task":
        """Return a new Task with completed=False.

        Returns:
            A new Task instance with the same id and description, but completed=False.
        """
        return Task(id=self.id, description=self.description, completed=False)

    def update_description(self, new_description: str) -> "Task":
        """Return a new Task with an updated description.

        Args:
            new_description: The new description for the task.

        Returns:
            A new Task instance with the updated description, preserving id and completed status.

        Raises:
            ValueError: If new_description is empty, whitespace-only, or exceeds 500 characters.
        """
        if not new_description or not new_description.strip():
            raise ValueError("Task description cannot be empty")
        if len(new_description) > MAX_DESCRIPTION_LENGTH:
            raise ValueError("Task description exceeds 500 characters")
        return Task(id=self.id, description=new_description, completed=self.completed)
