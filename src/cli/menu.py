"""CLI menu display and input handling."""

from src.services import task_service
from src.models.task import validate_task_id
from src.cli.display import (
    clear_console,
    format_task,
    display_success_message,
    display_error_message
)


def display_menu():
    """Display the main menu."""
    print("\n=== Todo Application ===")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Complete")
    print("6. Exit")


def handle_add_task():
    """Handle adding a new task."""
    print("\n--- Add Task ---")
    title = input("Enter task title: ").strip()
    description = input("Enter task description (optional, press Enter to skip): ").strip()

    try:
        task_id = task_service.add_task(title, description)
        display_success_message("Task added successfully!")
        print(f"   ID: {task_id}")
        print(f"   Title: {title}")
        print(f"   Description: {description if description else 'None'}")
    except ValueError as e:
        display_error_message(str(e))

    input("\nPress Enter to continue...")


def handle_view_tasks():
    """Handle viewing all tasks."""
    print("\n=== Your Tasks ===\n")

    all_tasks = task_service.get_all_tasks()

    if not all_tasks:
        print("No tasks yet. Add one to get started!")
    else:
        # Display each task
        for task_id, task_data in all_tasks:
            print(format_task(task_id, task_data))
            print()  # Blank line between tasks

        # Summary
        total = len(all_tasks)
        completed = sum(1 for _, task in all_tasks if task['completed'])
        incomplete = total - completed
        print("---")
        print(f"Total: {total} tasks ({completed} complete, {incomplete} incomplete)")

    input("\nPress Enter to continue...")


def handle_mark_complete():
    """Handle marking a task as complete."""
    print("\n--- Mark Complete ---")
    id_input = input("Enter task ID to mark as complete: ").strip()

    is_valid, task_id, error_msg = validate_task_id(id_input, task_service.tasks)

    if not is_valid:
        display_error_message(error_msg)
    else:
        task_service.mark_complete(task_id)
        task_data = task_service.tasks[task_id]
        display_success_message("Task marked as complete!")
        print(f"   ID: {task_id}")
        print(f"   Title: {task_data['title']}")

    input("\nPress Enter to continue...")


def handle_update_task():
    """Handle updating a task."""
    print("\n--- Update Task ---")
    id_input = input("Enter task ID to update: ").strip()

    is_valid, task_id, error_msg = validate_task_id(id_input, task_service.tasks)

    if not is_valid:
        display_error_message(error_msg)
        input("\nPress Enter to continue...")
        return

    # Get current values
    task_data = task_service.tasks[task_id]
    current_title = task_data['title']
    current_desc = task_data['description']

    print(f"Current title: {current_title}")
    new_title = input("Enter new title (or press Enter to keep current): ").strip()

    print(f"Current description: {current_desc if current_desc else 'None'}")
    new_desc_input = input("Enter new description (or press Enter to keep current): ")
    new_desc = new_desc_input if new_desc_input is not None else None

    # Determine what to update
    title_to_update = new_title if new_title else None
    desc_to_update = new_desc if new_desc_input else None

    try:
        if task_service.update_task(task_id, title=title_to_update, description=desc_to_update):
            updated_task = task_service.tasks[task_id]
            display_success_message("Task updated successfully!")
            print(f"   ID: {task_id}")
            print(f"   Title: {updated_task['title']}")
            print(f"   Description: {updated_task['description'] if updated_task['description'] else 'None'}")
        else:
            display_error_message(f"Task with ID {task_id} not found.")
    except ValueError as e:
        display_error_message(str(e))

    input("\nPress Enter to continue...")


def handle_delete_task():
    """Handle deleting a task."""
    print("\n--- Delete Task ---")
    id_input = input("Enter task ID to delete: ").strip()

    is_valid, task_id, error_msg = validate_task_id(id_input, task_service.tasks)

    if not is_valid:
        display_error_message(error_msg)
    else:
        if task_service.delete_task(task_id):
            display_success_message(f"Task deleted successfully! (ID: {task_id})")
        else:
            display_error_message(f"Task with ID {task_id} not found.")

    input("\nPress Enter to continue...")


def main_loop():
    """Main application loop."""
    while True:
        clear_console()
        display_menu()

        choice = input("\nSelect option: ").strip()

        if choice == '1':
            handle_add_task()
        elif choice == '2':
            handle_view_tasks()
        elif choice == '3':
            handle_update_task()
        elif choice == '4':
            handle_delete_task()
        elif choice == '5':
            handle_mark_complete()
        elif choice == '6':
            print("\nGoodbye! Your tasks will not be saved.")
            break
        else:
            display_error_message("Invalid option. Please select 1-6.")
            input("\nPress Enter to continue...")
