"""CLI menu interface for the Todo application.

This module provides the menu-driven console interface for interacting
with the todo application.
"""

from typing import Optional

from todo.services.task_service import TaskService, TaskNotFoundError


class TodoCLI:
    """Command-line interface for the Todo application.

    This class handles all user interactions including menu display,
    input validation, and routing to appropriate handlers.
    """

    def __init__(self, task_service: TaskService) -> None:
        """Initialize the CLI with a TaskService instance.

        Args:
            task_service: The TaskService to use for task operations.
        """
        self._task_service = task_service

    def _display_menu(self) -> None:
        """Display the main menu options."""
        print("\n=== Todo Application ===")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Complete")
        print("6. Mark Incomplete")
        print("7. Exit")

    def _get_menu_choice(self, prompt: str = "Enter your choice (1-7): ") -> int:
        """Get and validate a menu choice from the user.

        Args:
            prompt: The prompt to display to the user.

        Returns:
            The validated menu choice (1-7).
        """
        while True:
            try:
                choice = int(input(prompt).strip())
                if 1 <= choice <= 7:
                    return choice
                print("Please enter a number between 1 and 7.")
            except ValueError:
                print("Please enter a valid number.")

    def _get_task_id(self, prompt: str = "Enter task ID: ") -> Optional[int]:
        """Get and validate a task ID from the user.

        Args:
            prompt: The prompt to display to the user.

        Returns:
            The validated task ID (positive integer), or None if user cancels.
        """
        while True:
            try:
                task_id = int(input(prompt).strip())
                if task_id > 0:
                    return task_id
                print("Please enter a positive number.")
            except ValueError:
                print("Please enter a valid number.")

    def _get_description_input(self, prompt: str = "Enter task description: ") -> Optional[str]:
        """Get and validate a task description from the user.

        Args:
            prompt: The prompt to display to the user.

        Returns:
            The validated and trimmed description, or None if user cancels.
        """
        while True:
            description = input(prompt).strip()
            if description:
                return description
            print("Task description cannot be empty.")

    def _display_tasks(self) -> None:
        """Display all tasks in a formatted table."""
        tasks = self._task_service.get_all_tasks()
        if not tasks:
            print("\nNo tasks yet. Add a task to get started.")
            return

        print("\nID | Status   | Description")
        print("---+----------+" + "-" * 30)
        for task in tasks:
            status = "[X]" if task.completed else "[ ]"
            print(f"{task.id:<2} | {status}     | {task.description}")

    def handle_add_task(self) -> None:
        """Handle the Add Task menu option."""
        description = self._get_description_input()
        task = self._task_service.add_task(description)
        print(f"Task added successfully (ID: {task.id}).")

    def handle_view_tasks(self) -> None:
        """Handle the View Tasks menu option."""
        self._display_tasks()

    def handle_update_task(self) -> None:
        """Handle the Update Task menu option."""
        task_id = self._get_task_id()
        try:
            self._task_service.get_task(task_id)
        except TaskNotFoundError:
            print(f"Task with ID {task_id} not found.")
            return

        new_description = self._get_description_input("Enter new description: ")
        updated_task = self._task_service.update_task(task_id, new_description)
        print(f"Task {updated_task.id} updated.")

    def handle_delete_task(self) -> None:
        """Handle the Delete Task menu option."""
        task_id = self._get_task_id()
        try:
            self._task_service.delete_task(task_id)
            print(f"Task {task_id} deleted.")
        except TaskNotFoundError:
            print(f"Task with ID {task_id} not found.")

    def handle_mark_complete(self) -> None:
        """Handle the Mark Complete menu option."""
        task_id = self._get_task_id()
        try:
            updated_task = self._task_service.mark_complete(task_id)
            print(f"Task {updated_task.id} marked as complete.")
        except TaskNotFoundError:
            print(f"Task with ID {task_id} not found.")

    def handle_mark_incomplete(self) -> None:
        """Handle the Mark Incomplete menu option."""
        task_id = self._get_task_id()
        try:
            updated_task = self._task_service.mark_incomplete(task_id)
            print(f"Task {updated_task.id} marked as incomplete.")
        except TaskNotFoundError:
            print(f"Task with ID {task_id} not found.")

    def run(self) -> None:
        """Run the main menu loop."""
        while True:
            self._display_menu()
            choice = self._get_menu_choice()

            if choice == 1:
                self.handle_add_task()
            elif choice == 2:
                self.handle_view_tasks()
            elif choice == 3:
                self.handle_update_task()
            elif choice == 4:
                self.handle_delete_task()
            elif choice == 5:
                self.handle_mark_complete()
            elif choice == 6:
                self.handle_mark_incomplete()
            elif choice == 7:
                print("Goodbye!")
                break
