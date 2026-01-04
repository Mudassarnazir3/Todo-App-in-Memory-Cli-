# CLI Interface Contract: Task CRUD Operations

**Feature**: Task CRUD Operations
**Date**: 2026-01-04
**Type**: Command-Line Interface Contract
**Status**: Complete

## Overview

This document defines the contract for the command-line interface, including menu structure, user inputs, outputs, and error handling. This serves as the "API contract" for the CLI application.

## Menu Interface

### Main Menu

**Display Format**:
```
=== Todo Application ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Complete
6. Exit
Select option:
```

**Input**: Single digit (1-6)

**Behavior**:
- Display menu after each operation completes
- Clear console before displaying menu (cross-platform)
- Loop until option 6 (Exit) selected
- Invalid option: Display error, re-display menu

**Exit Condition**: User selects option 6

---

## Operation Contracts

### 1. Add Task (Create)

**Menu Option**: 1

**User Flow**:
```
Enter task title: <user input>
Enter task description (optional, press Enter to skip): <user input>
```

**Inputs**:
| Parameter | Type | Required | Constraints |
|-----------|------|----------|-------------|
| title | string | Yes | Non-empty, trimmed |
| description | string | No | Can be empty |

**Success Output**:
```
✅ Task added successfully!
   ID: {id}
   Title: {title}
   Description: {description or "None"}
```

**Error Cases**:
| Error | Condition | Output |
|-------|-----------|--------|
| Empty title | `title.strip() == ""` | `❌ Error: Task title cannot be empty. Please try again.` |

**Post-Operation**: Return to main menu

---

### 2. View Tasks (Read All)

**Menu Option**: 2

**User Flow**: No input required, displays task list immediately

**Output (Non-empty list)**:
```
=== Your Tasks ===

[1] Buy groceries
    Description: Milk, eggs, bread
    Status: ❌ Incomplete

[2] Write report
    Description: Q4 summary
    Status: ✅ Complete

[3] Call dentist
    Status: ❌ Incomplete

---
Total: 3 tasks (1 complete, 2 incomplete)
```

**Output (Empty list)**:
```
=== Your Tasks ===

No tasks yet. Add one to get started!
```

**Display Rules**:
- Tasks shown in insertion order (dictionary iteration order)
- Bracket format for ID: `[{id}]`
- Indented description (only shown if not empty)
- Unicode status indicators: ✅ (complete), ❌ (incomplete)
- Summary line with total count and breakdown

**Post-Operation**: Return to main menu

---

### 3. Update Task (Update)

**Menu Option**: 3

**User Flow**:
```
Enter task ID to update: <user input>
Current title: {current_title}
Enter new title (or press Enter to keep current): <user input>
Current description: {current_description or "None"}
Enter new description (or press Enter to keep current): <user input>
```

**Inputs**:
| Parameter | Type | Required | Constraints |
|-----------|------|----------|-------------|
| task_id | integer | Yes | Must exist in tasks |
| new_title | string | No (can keep current) | If provided, must be non-empty |
| new_description | string | No (can keep current) | Can be empty |

**Success Output**:
```
✅ Task updated successfully!
   ID: {id}
   Title: {new_title}
   Description: {new_description or "None"}
```

**Error Cases**:
| Error | Condition | Output |
|-------|-----------|--------|
| Invalid ID format | Cannot convert to int | `❌ Error: Task ID must be a number.` |
| Non-existent ID | ID not in tasks | `❌ Error: Task with ID {id} not found.` |
| Empty new title | `new_title.strip() == ""` when user provides input | `❌ Error: Task title cannot be empty. Update cancelled.` |

**Special Behavior**:
- Pressing Enter without input keeps the current value
- At least one field must be updated (or operation is no-op but succeeds)
- Completed status is NOT updated by this operation

**Post-Operation**: Return to main menu

---

### 4. Delete Task (Delete)

**Menu Option**: 4

**User Flow**:
```
Enter task ID to delete: <user input>
```

**Inputs**:
| Parameter | Type | Required | Constraints |
|-----------|------|----------|-------------|
| task_id | integer | Yes | Must exist in tasks |

**Success Output**:
```
✅ Task deleted successfully! (ID: {id})
```

**Error Cases**:
| Error | Condition | Output |
|-------|-----------|--------|
| Invalid ID format | Cannot convert to int | `❌ Error: Task ID must be a number.` |
| Non-existent ID | ID not in tasks | `❌ Error: Task with ID {id} not found.` |

**Post-Operation**: Return to main menu

---

### 5. Mark Complete (Update Status)

**Menu Option**: 5

**User Flow**:
```
Enter task ID to mark as complete: <user input>
```

**Inputs**:
| Parameter | Type | Required | Constraints |
|-----------|------|----------|-------------|
| task_id | integer | Yes | Must exist in tasks |

**Success Output**:
```
✅ Task marked as complete!
   ID: {id}
   Title: {title}
```

**Error Cases**:
| Error | Condition | Output |
|-------|-----------|--------|
| Invalid ID format | Cannot convert to int | `❌ Error: Task ID must be a number.` |
| Non-existent ID | ID not in tasks | `❌ Error: Task with ID {id} not found.` |

**Special Behavior**:
- Operation is idempotent: marking an already-complete task succeeds with same output
- No "uncomplete" operation in Phase I

**Post-Operation**: Return to main menu

---

### 6. Exit

**Menu Option**: 6

**User Flow**: No input required

**Output**:
```
Goodbye! Your tasks will not be saved.
```

**Behavior**:
- Display farewell message
- Exit application with status code 0
- All data lost (in-memory only)

---

## Global Interface Rules

### Console Clearing

**When**: Before displaying main menu

**Implementation**: Cross-platform clear
- Windows: `os.system('cls')`
- Unix/Linux/macOS: `os.system('clear')`
- Detection: `os.name == 'nt'` for Windows

### Input Handling

**Prompt Format**: `{question}: ` (space after colon)

**Input Processing**:
- Always strip whitespace: `input().strip()`
- Case-sensitive (no automatic upper/lower conversion)
- Ctrl+C: Allow user to exit (graceful KeyboardInterrupt handling)

### Error Display Format

**Pattern**: `❌ Error: {specific_error_message}`

**Behavior**:
- Display error immediately after invalid input
- Pause briefly (optional: `input("Press Enter to continue...")`)
- Return to main menu

### Success Display Format

**Pattern**: `✅ {action} successfully!`

**Behavior**:
- Display success message with relevant details
- Pause briefly (optional: `input("Press Enter to continue...")`)
- Return to main menu

---

## Input Validation Contract

### Task ID Validation

```python
def validate_task_id(id_input: str, tasks: dict) -> tuple[bool, int, str]:
    """
    Validates task ID from user input.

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
```

### Title Validation

```python
def validate_title(title: str) -> tuple[bool, str]:
    """
    Validates task title.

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
```

---

## Performance Contracts

**Requirements** (from spec):
- **SC-001**: Add task operation completes in under 10 seconds (interactive time)
- **SC-002**: View tasks operation completes in under 3 seconds (for 100+ tasks)

**Guarantees**:
- Menu display: Immediate (< 100ms)
- All operations: Synchronous, blocking (no async needed for Phase I)
- Console clearing: Near-instant (< 50ms)

---

## Cross-Platform Compatibility

**Supported Platforms**:
- Windows 10/11 (tested with Python 3.13+)
- Linux (Ubuntu 20.04+, Python 3.13+)
- macOS (11+, Python 3.13+)

**Platform-Specific Handling**:
- Console clearing: Detected via `os.name`
- Line endings: Handled automatically by Python
- Unicode support: UTF-8 encoding assumed (✅/❌ symbols)

**Fallback**:
- If Unicode symbols not supported: Use ASCII (OK/X or [✓]/[ ])

---

## Contract Compliance

This CLI interface contract satisfies:
- ✅ FR-011: Menu-driven interface with all required options
- ✅ FR-012: Console clearing between operations
- ✅ FR-013: Standard input for all user input
- ✅ FR-014: Standard output for all display
- ✅ FR-010: Clear error messages for all failure cases
- ✅ SC-006: Self-documenting menu (no external docs needed)

All user stories (P1-P4) are fully supported by this interface contract.
