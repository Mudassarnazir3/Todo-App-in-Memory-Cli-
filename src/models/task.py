"""Task validation functions."""


def validate_title(title: str) -> tuple[bool, str]:
    """
    Validate task title.

    Args:
        title: Title string to validate

    Returns:
        Tuple of (is_valid, error_message)
        - is_valid: True if valid, False otherwise
        - error_message: Error description (empty string if valid)
    """
    if not title or not title.strip():
        return (False, "Task title cannot be empty.")

    return (True, "")


def validate_task_id(id_input: str, tasks: dict) -> tuple[bool, int, str]:
    """
    Validate task ID from user input.

    Args:
        id_input: Raw input string from user
        tasks: Current tasks dictionary

    Returns:
        Tuple of (is_valid, task_id, error_message)
        - is_valid: True if valid, False otherwise
        - task_id: Parsed integer ID (0 if invalid)
        - error_message: Error description (empty string if valid)
    """
    try:
        task_id = int(id_input)
    except ValueError:
        return (False, 0, "Task ID must be a number.")

    if task_id not in tasks:
        return (False, 0, f"Task with ID {task_id} not found.")

    return (True, task_id, "")
