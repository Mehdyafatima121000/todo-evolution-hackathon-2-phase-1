"""
Entry point for the Todo Evolution Phase I application.
This file serves as the main entry point as required by FR-001.
Implements an interactive REPL-style CLI with a `>` prompt.
"""

import sys
import os
from typing import Optional

# Properly handle imports when run as script or imported as module
if __name__ == "__main__":
    # When run as a script, add src to path to enable imports
    import pathlib
    sys.path.insert(0, str(pathlib.Path(__file__).parent.parent))
    from services.todo_service import TodoService
else:
    # When imported as a module, use relative import
    from .services.todo_service import TodoService


def print_help():
    """Print help information for available commands."""
    help_text = """
Available commands:
  add <title> [<description>]    - Add a new task
  view                           - View all tasks
  update <id> <new_title>        - Update a task title
  delete <id>                    - Delete a task
  complete <id>                  - Mark a task as complete
  help                           - Show this help message
  exit                           - Exit the application
"""
    print(help_text)


def parse_command(user_input: str) -> tuple:
    """Parse user input into command and arguments, handling quoted strings."""
    import re

    # Extract command first
    parts = user_input.strip().split()
    if not parts:
        return "", []

    command = parts[0].lower()
    args_str = ' '.join(parts[1:])

    # Use regex to split the arguments, respecting quoted strings
    # This pattern matches either quoted strings or unquoted words
    arg_pattern = r'"([^"]*)"|\'([^\']*)\'|(\S+)'
    matches = re.findall(arg_pattern, args_str)

    # Each match is a tuple with 3 elements, only one will have a value
    args = [match[0] or match[1] or match[2] for match in matches]

    return command, args


def handle_add(service: TodoService, args: list) -> int:
    """Handle the add command."""
    if len(args) < 1:
        print("Error: Task title is required. Usage: add <title> [<description>]")
        return 1

    # For the add command, if there are 2 or more args, the last one is the description
    # Otherwise, all args are part of the title
    if len(args) >= 2:
        # If there are 2+ arguments, the last one is the description
        title = " ".join(args[:-1])
        description = args[-1]
    else:
        # If there's only 1 argument, it's the title with no description
        title = args[0]
        description = None

    try:
        task = service.add_task(title, description)
        print(f"Task added successfully with ID: {task.id}")
        return 0
    except ValueError as e:
        print(f"Error: {str(e)}", file=sys.stderr)
        return 1


def handle_view(service: TodoService, args: list) -> int:
    """Handle the view command."""
    tasks = service.get_all_tasks()

    if not tasks:
        print("No tasks found.")
        return 0

    print("ID\tStatus\tTitle")
    print("--\t------\t-----")
    for task in tasks:
        status = "X" if task.completed else "O"
        print(f"{task.id}\t{status}\t{task.title}")
        if task.description:
            print(f"\t\tDescription: {task.description}")

    return 0


def handle_update(service: TodoService, args: list) -> int:
    """Handle the update command."""
    if len(args) < 2:
        print("Error: Task ID and new title are required. Usage: update <id> <new_title>")
        return 1

    try:
        task_id = int(args[0])
    except ValueError:
        print("Error: Task ID must be a number")
        return 1

    new_title = " ".join(args[1:])

    success = service.update_task(task_id, new_title)
    if success:
        print(f"Task {task_id} updated successfully")
        return 0
    else:
        print(f"Error: Task with ID {task_id} not found", file=sys.stderr)
        return 1


def handle_delete(service: TodoService, args: list) -> int:
    """Handle the delete command."""
    if len(args) < 1:
        print("Error: Task ID is required. Usage: delete <id>")
        return 1

    try:
        task_id = int(args[0])
    except ValueError:
        print("Error: Task ID must be a number")
        return 1

    success = service.delete_task(task_id)
    if success:
        print(f"Task {task_id} deleted successfully")
        return 0
    else:
        print(f"Error: Task with ID {task_id} not found", file=sys.stderr)
        return 1


def handle_complete(service: TodoService, args: list) -> int:
    """Handle the complete command."""
    if len(args) < 1:
        print("Error: Task ID is required. Usage: complete <id>")
        return 1

    try:
        task_id = int(args[0])
    except ValueError:
        print("Error: Task ID must be a number")
        return 1

    success = service.mark_completed(task_id)
    if success:
        print(f"Task {task_id} marked as complete")
        return 0
    else:
        print(f"Error: Task with ID {task_id} not found", file=sys.stderr)
        return 1


def main():
    """Main entry point for the interactive CLI application."""
    # Initialize the service
    service = TodoService()

    print("Welcome to the Todo Evolution Phase I application!")
    print("Type 'help' for available commands or 'exit' to quit.")

    while True:
        try:
            # Print the prompt and get user input
            user_input = input("> ").strip()

            if not user_input:
                continue

            command, args = parse_command(user_input)

            if command in ('exit', 'quit'):
                print("Goodbye!")
                break
            elif command == 'help':
                print_help()
            elif command == 'add':
                handle_add(service, args)
            elif command in ('view', 'list'):
                handle_view(service, args)
            elif command == 'update':
                handle_update(service, args)
            elif command == 'delete':
                handle_delete(service, args)
            elif command in ('complete', 'done'):
                handle_complete(service, args)
            else:
                print(f"Unknown command: '{command}'. Type 'help' for available commands.")

        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except EOFError:
            print("\nGoodbye!")
            break

    return 0


if __name__ == "__main__":
    sys.exit(main())