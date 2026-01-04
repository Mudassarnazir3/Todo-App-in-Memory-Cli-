# Data Model: Task CRUD Operations

**Feature**: Task CRUD Operations
**Date**: 2026-01-04
**Status**: Complete

## Overview

This document defines the data model for the Task entity and the in-memory storage structure. The model is designed for simplicity and Phase I constraints (in-memory only, no persistence).

## Entities

### Task

Represents a single todo item with tracking for completion status.

**Attributes**:

| Attribute | Type | Required | Default | Constraints | Description |
|-----------|------|----------|---------|-------------|-------------|
| id | int | Yes (auto) | auto-increment | Unique, positive integer, sequential | Unique identifier for the task |
| title | str | Yes | - | Non-empty, stripped of whitespace | Primary description of the task |
| description | str | No | "" (empty string) | - | Optional additional details |
| completed | bool | Yes | False | - | Completion status flag |

**Validation Rules**:

1. **ID Generation** (FR-002):
   - Auto-generated sequential integers starting from 1
   - Managed by `next_id` counter in TaskService
   - Never reused, even after task deletion

2. **Title Validation** (FR-009):
   - MUST NOT be empty or whitespace-only
   - Leading/trailing whitespace trimmed before storage
   - Validation: `if not title.strip(): raise ValueError("Title cannot be empty")`

3. **Description Validation**:
   - Optional field
   - Empty string ("") if not provided
   - No length constraints for Phase I

4. **Completed Validation** (FR-008):
   - Always initialized to False for new tasks
   - Can only be set to True via "Mark Complete" operation
   - Boolean type enforced

**State Transitions**:

```
[New Task]
   ↓ (created with completed=False)
[Incomplete Task]
   ↓ (mark_complete operation)
[Complete Task]
```

Note: Phase I does not support "uncompleting" tasks - one-way transition only.

**Invariants**:
- ID is immutable once assigned
- ID uniqueness is guaranteed by sequential generation
- Title is never empty in stored tasks (enforced by validation)
- Completed flag is always boolean (True/False)

## Data Storage Structure

### In-Memory Storage

**Storage Type**: Dictionary (Python dict)

**Structure**:
```python
# Global storage
tasks: dict[int, dict[str, Any]] = {}
next_id: int = 1

# Task representation
task_dict = {
    'title': str,
    'description': str,
    'completed': bool
}

# Example populated storage
tasks = {
    1: {
        'title': 'Buy groceries',
        'description': 'Milk, eggs, bread',
        'completed': False
    },
    2: {
        'title': 'Write report',
        'description': 'Q4 summary',
        'completed': True
    },
    3: {
        'title': 'Call dentist',
        'description': '',
        'completed': False
    }
}
next_id = 4  # Next task will get ID 4
```

**Rationale**:
- **Dictionary over list**: O(1) lookup by ID for update/delete/mark_complete operations
- **ID as key**: Natural mapping, simplifies validation ("ID exists" = `id in tasks`)
- **Task as dict value**: Keeps implementation simple without requiring classes/dataclasses
- **Separate next_id counter**: Ensures IDs are never reused, even after deletions

**Operations Complexity**:
- Create: O(1) - dictionary insertion
- Read (single): O(1) - dictionary lookup by key
- Read (all): O(n) - iterate over dictionary values
- Update: O(1) - dictionary lookup + update
- Delete: O(1) - dictionary deletion by key
- Mark Complete: O(1) - dictionary lookup + boolean update

### Memory Lifecycle

**Initialization**:
- Empty dictionary at application start
- `next_id = 1`

**Runtime**:
- Tasks added to dictionary as IDs are generated
- Dictionary grows with each task creation
- Dictionary shrinks with each task deletion
- `next_id` only increments, never decrements

**Termination** (FR-015):
- All data lost when application exits
- No persistence mechanism
- Fresh state on next application launch

**Capacity**:
- Performance goal: Handle 100+ tasks (SC-005)
- Dictionary overhead: ~240 bytes per entry (Python 3.13)
- Estimated memory for 100 tasks: ~50KB (negligible for Phase I)

## Relationships

**Current Phase**: No relationships

For future phases, potential relationships include:
- Task → User (many-to-one, when authentication added)
- Task → Category (many-to-one, when categorization added)
- Task → Task (self-referential, for subtasks)

These are explicitly out of scope for Phase I.

## Data Access Patterns

### Primary Access Patterns

1. **View All Tasks** (User Story 1, P1):
   - Pattern: Iterate over all tasks, display with formatting
   - Operation: `for task_id, task_data in tasks.items()`
   - Frequency: High (after most operations)

2. **Add Task** (User Story 1, P1):
   - Pattern: Generate ID, create task dict, insert into storage
   - Operation: `tasks[next_id] = {title, description, completed}`
   - Frequency: High

3. **Mark Complete** (User Story 2, P2):
   - Pattern: Validate ID exists, update completed flag
   - Operation: `tasks[id]['completed'] = True`
   - Frequency: Medium

4. **Update Task** (User Story 3, P3):
   - Pattern: Validate ID exists, update title/description
   - Operation: `tasks[id].update({title, description})`
   - Frequency: Low

5. **Delete Task** (User Story 4, P4):
   - Pattern: Validate ID exists, remove from storage
   - Operation: `del tasks[id]`
   - Frequency: Low

### Edge Case Handling

1. **Empty Task List**:
   - `tasks = {}` (empty dictionary)
   - View operation: Display "No tasks yet. Add one to get started!"

2. **Non-existent ID**:
   - Check: `if id not in tasks`
   - Response: Error message "Task with ID {id} not found"

3. **ID Overflow** (theoretical):
   - Python 3 integers have unlimited precision
   - Not a practical concern for Phase I

## Data Model Summary

**Simplicity**: Single entity (Task), single storage structure (dictionary)

**Compliance**:
- ✅ FR-002: Auto-generated sequential IDs
- ✅ FR-003: In-memory storage only
- ✅ FR-008: New tasks default to incomplete
- ✅ FR-009: Title validation (non-empty)
- ✅ FR-015: No persistence

**Phase I Constraints Respected**:
- No database schema
- No ORM or data access layer
- No serialization/deserialization
- Simple Python built-in data structures only
