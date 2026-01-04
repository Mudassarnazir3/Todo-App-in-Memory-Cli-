"""Output formatting and console display functions."""

import os


def clear_console():
    """Clear console output for cross-platform compatibility."""
    os.system('cls' if os.name == 'nt' else 'clear')


def format_task(task_id: int, task_data: dict) -> str:
    """
    Format a single task for display.

    Args:
        task_id: Task ID
        task_data: Task dictionary with title, description, completed

    Returns:
        Formatted string for task display
    """
    title = task_data['title']
    description = task_data['description']
    completed = task_data['completed']

    # Status symbol
    status = "✅ Complete" if completed else "❌ Incomplete"

    # Build output
    lines = [f"[{task_id}] {title}"]

    # Add description if present
    if description:
        lines.append(f"    Description: {description}")

    lines.append(f"    Status: {status}")

    return '\n'.join(lines)


def display_success_message(message: str):
    """
    Display a success message with consistent formatting.

    Args:
        message: Success message to display
    """
    print(f"✅ {message}")


def display_error_message(message: str):
    """
    Display an error message with consistent formatting.

    Args:
        message: Error message to display
    """
    print(f"❌ Error: {message}")
