"""Task service layer for CRUD operations."""

from src.models.task import validate_title, validate_task_id

# Global storage
tasks: dict[int, dict[str, any]] = {}
next_id: int = 1


def add_task(title: str, description: str = "") -> int:
    """
    Create a new task with auto-generated ID.

    Args:
        title: Task title (required, non-empty)
        description: Task description (optional)

    Returns:
        Generated task ID

    Raises:
        ValueError: If title is empty
    """
    global next_id

    # Validate title
    is_valid, error_msg = validate_title(title)
    if not is_valid:
        raise ValueError(error_msg)

    # Create task
    task_id = next_id
    tasks[task_id] = {
        'title': title.strip(),
        'description': description.strip() if description else "",
        'completed': False
    }

    next_id += 1
    return task_id


def get_all_tasks() -> list[tuple[int, dict]]:
    """
    Get all tasks.

    Returns:
        List of (task_id, task_dict) tuples in insertion order
    """
    return [(task_id, task_data) for task_id, task_data in tasks.items()]


def mark_complete(task_id: int) -> bool:
    """
    Mark a task as complete.

    Args:
        task_id: ID of task to mark complete

    Returns:
        True if successful, False if task not found
    """
    if task_id not in tasks:
        return False

    tasks[task_id]['completed'] = True
    return True


def update_task(task_id: int, title: str = None, description: str = None) -> bool:
    """
    Update task title and/or description.

    Args:
        task_id: ID of task to update
        title: New title (None to keep current)
        description: New description (None to keep current)

    Returns:
        True if successful, False if task not found

    Raises:
        ValueError: If new title is empty
    """
    if task_id not in tasks:
        return False

    # Validate new title if provided
    if title is not None:
        is_valid, error_msg = validate_title(title)
        if not is_valid:
            raise ValueError(error_msg)
        tasks[task_id]['title'] = title.strip()

    # Update description if provided
    if description is not None:
        tasks[task_id]['description'] = description.strip()

    return True


def delete_task(task_id: int) -> bool:
    """
    Delete a task.

    Args:
        task_id: ID of task to delete

    Returns:
        True if successful, False if task not found
    """
    if task_id not in tasks:
        return False

    del tasks[task_id]
    return True
