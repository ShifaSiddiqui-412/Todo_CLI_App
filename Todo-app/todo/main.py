"""Main entry point for the Todo application.

This module provides the application bootstrap and entry point.
"""

import sys


def main() -> None:
    """Run the Todo application.

    This function:
    1. Validates Python version (3.8+)
    2. Initializes the TaskService
    3. Launches the CLI menu loop
    4. Handles graceful exit (KeyboardInterrupt)
    """
    # Validate Python version (3.8+ per spec)
    if sys.version_info < (3, 8):
        print("Error: Python 3.8 or higher is required.")
        print(f"Current version: {sys.version}")
        sys.exit(1)

    try:
        from todo.services.task_service import TaskService
        from todo.cli.menu import TodoCLI

        # Initialize services
        task_service = TaskService()
        cli = TodoCLI(task_service)

        # Run the application
        cli.run()

    except KeyboardInterrupt:
        print("\n\nGoodbye!")
        sys.exit(0)


if __name__ == "__main__":
    main()
