# Quickstart: Task CRUD Operations

**Feature**: Task CRUD Operations
**Date**: 2026-01-04
**Status**: Complete

## Overview

This quickstart guide provides developers (Claude Code) with everything needed to implement the Task CRUD feature, including implementation order, key decisions, and validation criteria.

## Prerequisites

- Python 3.13+ installed
- No external dependencies required (pure Python standard library)
- Text editor or IDE (for reviewing generated code)
- Terminal/command prompt for running the application

## Implementation Summary

**What**: Command-line Todo application with full CRUD operations (Create, Read, Update, Delete, Mark Complete)

**Why**: Phase I proof-of-concept for spec-driven development approach with Claude Code

**How**: Pure Python 3.13+ CLI using in-memory dictionary storage, menu-driven interface, no external libraries

**Scope**: Single-user, single-session, in-memory only (no persistence)

## Quick Reference

### File Structure
```
src/
├── models/
│   └── task.py              # Task data validation
├── services/
│   └── task_service.py      # CRUD operations, ID management
├── cli/
│   ├── menu.py              # Menu display and routing
│   └── display.py           # Output formatting
└── main.py                  # Entry point, main loop
```

### Key Technical Decisions

| Decision | Choice | Rationale |
|----------|--------|-----------|
| **Language** | Python 3.13+ | Per spec requirements, beginner-friendly |
| **Storage** | Dictionary (dict) | O(1) lookups, insertion order preserved |
| **Testing** | Manual only | Not requested in spec, Phase I prototype |
| **Dependencies** | None | Spec constraint: no external libraries |
| **ID Strategy** | Sequential integers | Simple, predictable, compliant with FR-002 |
| **Console Clearing** | os.system() | Cross-platform, built-in |

### Data Model Quick Reference

**Task Structure**:
```python
task = {
    'title': str,        # Required, non-empty
    'description': str,  # Optional, default ""
    'completed': bool    # Default False
}

# Storage
tasks: dict[int, dict] = {}  # {id: task}
next_id: int = 1
```

## Implementation Order

Follow this sequence to ensure dependencies are satisfied:

### Phase 1: Core Data (models/)
1. **src/models/task.py**
   - Define task validation functions
   - Title validation (non-empty check)
   - No class needed - use dictionaries

### Phase 2: Business Logic (services/)
2. **src/services/task_service.py**
   - Initialize storage: `tasks = {}`, `next_id = 1`
   - Implement CRUD operations:
     - `add_task(title, description)` → returns task_id
     - `get_all_tasks()` → returns list of (id, task) tuples
     - `get_task(task_id)` → returns task or None
     - `update_task(task_id, title, description)` → returns bool
     - `delete_task(task_id)` → returns bool
     - `mark_complete(task_id)` → returns bool
   - ID management: increment `next_id` on each add

### Phase 3: User Interface (cli/)
3. **src/cli/display.py**
   - Console clearing function (cross-platform)
   - Task list formatting (with ✅/❌ symbols)
   - Success/error message formatting

4. **src/cli/menu.py**
   - Menu display function
   - Input validation (ID format, title non-empty)
   - Operation handlers (add, view, update, delete, mark_complete)
   - Main menu loop

### Phase 4: Application Entry (root)
5. **src/main.py**
   - Import menu loop
   - Entry point: `if __name__ == '__main__':`
   - Exception handling (graceful Ctrl+C)
   - Farewell message on exit

## Validation Checklist

Before considering implementation complete, verify:

### Functional Requirements
- [ ] FR-001: Add task with title (required) and description (optional)
- [ ] FR-002: Auto-generated sequential IDs starting from 1
- [ ] FR-003: Tasks stored in memory only
- [ ] FR-004: View displays ID, title, description, completion status
- [ ] FR-005: Mark task complete by ID
- [ ] FR-006: Update task title/description by ID
- [ ] FR-007: Delete task by ID
- [ ] FR-008: New tasks default to incomplete
- [ ] FR-009: Title validation (non-empty)
- [ ] FR-010: Error messages for invalid IDs
- [ ] FR-011: Menu with 6 options (Add, View, Update, Delete, Mark Complete, Exit)
- [ ] FR-012: Console clearing between operations
- [ ] FR-013: Input via standard input
- [ ] FR-014: Output via standard output
- [ ] FR-015: No persistence (data lost on exit)

### User Stories (Acceptance Scenarios)
- [ ] **P1 - Add and View**: Can add task with title, view it in list
- [ ] **P1 - Add and View**: Can add task with title + description
- [ ] **P1 - Add and View**: Viewing tasks shows all details correctly
- [ ] **P2 - Mark Complete**: Can mark task complete by ID
- [ ] **P2 - Mark Complete**: Completed tasks visually distinguished
- [ ] **P2 - Mark Complete**: Invalid ID shows error message
- [ ] **P3 - Update**: Can update task title
- [ ] **P3 - Update**: Can update task description only
- [ ] **P3 - Update**: Invalid ID shows error message
- [ ] **P4 - Delete**: Can delete task by ID
- [ ] **P4 - Delete**: Deleted task no longer appears
- [ ] **P4 - Delete**: Invalid ID shows error message

### Edge Cases
- [ ] Empty title rejected with error message
- [ ] Non-existent ID operations show appropriate errors
- [ ] Empty task list shows friendly message
- [ ] Invalid input (non-numeric ID) handled gracefully
- [ ] Exit message confirms no persistence

### Success Criteria
- [ ] SC-001: Add task completes in under 10 seconds
- [ ] SC-002: View tasks completes in under 3 seconds
- [ ] SC-003: All CRUD operations work without errors
- [ ] SC-004: All invalid inputs show clear error messages
- [ ] SC-005: Handles 100+ tasks without performance issues
- [ ] SC-006: Menu is self-documenting

## Testing Procedure (Manual)

Since automated tests are not included in Phase I, follow this manual testing script:

### Test Script 1: Basic CRUD Flow
```
1. Run application: python src/main.py
2. Select "1" → Add task
   - Title: "Test task 1"
   - Description: "Test description"
   - Verify: Success message shows ID 1
3. Select "2" → View tasks
   - Verify: Task 1 appears with correct title, description, incomplete status
4. Select "5" → Mark complete
   - ID: 1
   - Verify: Success message
5. Select "2" → View tasks
   - Verify: Task 1 shows ✅ Complete
6. Select "3" → Update task
   - ID: 1
   - New title: "Updated task 1"
   - Keep description (press Enter)
   - Verify: Success message
7. Select "2" → View tasks
   - Verify: Task 1 shows updated title
8. Select "4" → Delete task
   - ID: 1
   - Verify: Success message
9. Select "2" → View tasks
   - Verify: "No tasks yet" message
10. Select "6" → Exit
    - Verify: Farewell message appears
```

### Test Script 2: Error Handling
```
1. Run application
2. Select "1" → Add task
   - Title: (press Enter without input)
   - Verify: Error message "Task title cannot be empty"
3. Select "5" → Mark complete
   - ID: 999 (non-existent)
   - Verify: Error message "Task with ID 999 not found"
4. Select "3" → Update task
   - ID: abc (invalid format)
   - Verify: Error message "Task ID must be a number"
5. Select "2" → View tasks (with empty list)
   - Verify: Friendly "No tasks yet" message
```

### Test Script 3: Multi-Task Handling
```
1. Run application
2. Add 5 tasks with different titles and descriptions
3. View tasks → Verify all 5 appear in order
4. Mark tasks 1, 3, 5 as complete
5. View tasks → Verify completed tasks show ✅
6. Update task 2
7. Delete task 4
8. View tasks → Verify correct state (4 tasks, 3 complete)
```

## Common Implementation Pitfalls

### ❌ Don't:
- Use classes for Task (keep it simple with dicts)
- Add external libraries (violates spec)
- Implement persistence (violates Phase I constraint)
- Skip input validation
- Use global variables without encapsulation
- Forget cross-platform console clearing

### ✅ Do:
- Use dictionaries for storage
- Validate at CLI boundary
- Provide clear error messages
- Strip whitespace from inputs
- Handle Ctrl+C gracefully
- Test manually with all scenarios

## Developer Notes

**For Claude Code**:
- Follow the implementation order strictly (models → services → cli → main)
- Each file should be complete and functional before moving to next
- Reference the contracts (cli-interface.md) for exact output formats
- Reference data-model.md for storage structure
- Keep code simple and beginner-friendly (this is Python 3.13+, no fancy features needed)
- No premature optimization - Phase I is about correctness, not performance

**For Human Reviewers**:
- Test with the manual test scripts above
- Verify all checklist items before approval
- Check that output matches contract specifications exactly (including Unicode symbols)
- Confirm cross-platform compatibility (Windows, Linux, macOS)

## Next Steps

After implementation:
1. Complete manual testing with all test scripts
2. Review against functional requirements checklist
3. Verify user story acceptance scenarios
4. If all pass: Ready for `/sp.git.commit_pr`
5. If failures: Document issues and iterate

## Questions?

Refer to:
- **Spec**: `specs/001-task-crud/spec.md` for requirements
- **Plan**: `specs/001-task-crud/plan.md` for architecture
- **Data Model**: `specs/001-task-crud/data-model.md` for storage details
- **Contracts**: `specs/001-task-crud/contracts/cli-interface.md` for interface spec
- **Research**: `specs/001-task-crud/research.md` for design decisions
