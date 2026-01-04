# Research: Task CRUD Operations

**Feature**: Task CRUD Operations
**Date**: 2026-01-04
**Status**: Complete

## Overview

This document resolves the "NEEDS CLARIFICATION" items identified in the Technical Context and provides best practices research for implementing a Python CLI Todo application.

## Research Items

### 1. Testing Strategy

**Question**: Should automated tests be included for this Phase I feature?

**Decision**: No automated tests for Phase I

**Rationale**:
- The specification does not explicitly request automated tests
- Constitution (Principle IV) states: "Tests are OPTIONAL and only created when explicitly requested in specifications"
- Phase I is a prototype/proof-of-concept for the spec-driven development approach
- Manual testing via the CLI is sufficient for validating the 4 user stories
- Future phases can add comprehensive test coverage if needed

**Alternatives Considered**:
1. **Full TDD with pytest** - Rejected: Over-engineering for Phase I prototype, not requested in spec
2. **Manual testing only** - Selected: Appropriate for Phase I scope and constitution requirements
3. **Minimal smoke tests** - Rejected: Would still require pytest dependency, violating "no external libraries" constraint

**Impact on Technical Context**:
- **Testing**: Manual testing only (no automated test framework)

---

### 2. Python CLI Best Practices for Menu-Driven Applications

**Research Focus**: Standard patterns for building interactive CLI menus in Python 3.13+

**Findings**:

**Input/Output Handling**:
- Use `input()` for user prompts (built-in, cross-platform)
- Use `print()` for output (standard output)
- Format output with f-strings for readability
- Console clearing: `os.system('cls' if os.name == 'nt' else 'clear')` for cross-platform support

**Menu Structure Pattern**:
```python
def display_menu():
    print("\n=== Todo Application ===")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Complete")
    print("6. Exit")

def main_loop():
    while True:
        display_menu()
        choice = input("Select option: ")
        # Route to appropriate handler
```

**Error Handling**:
- Validate user input before processing
- Provide clear, actionable error messages
- Use try/except for type conversion (e.g., string to int for IDs)
- Never crash - always return to menu

**Best Practices Applied**:
- Single responsibility: separate menu display, input handling, and business logic
- Clear visual hierarchy with separators and whitespace
- Numbered menu options (1-6) for easy selection
- Explicit exit option rather than Ctrl+C
- Input validation at the CLI layer before calling service layer

---

### 3. In-Memory Data Structure Selection

**Research Focus**: Best data structure for storing tasks in memory with CRUD operations

**Options Evaluated**:

1. **List of dictionaries**
   - Pros: Simple, JSON-like structure, easy to understand
   - Cons: ID lookup requires iteration, manual ID management

2. **Dictionary with ID as key**
   - Pros: O(1) lookup by ID, natural key-value mapping
   - Cons: Iteration order (Python 3.7+ guarantees insertion order)

3. **List of dataclass/namedtuple objects**
   - Pros: Type hints, attribute access, immutability (namedtuple)
   - Cons: More complex for simple use case

**Decision**: Dictionary with integer ID as key, Task dictionary as value

**Rationale**:
- Fast O(1) lookups for update, delete, mark complete operations (by ID)
- Insertion order preserved in Python 3.7+, so iteration is predictable
- Simple to implement without external dependencies
- ID management: track `next_id` counter, increment on each add
- Natural mapping: `tasks = {1: {...}, 2: {...}, 3: {...}}`

**Data Structure**:
```python
tasks = {}  # {id: {title, description, completed}}
next_id = 1

# Example task:
# {
#   1: {
#     'title': 'Buy groceries',
#     'description': 'Milk, eggs, bread',
#     'completed': False
#   }
# }
```

---

### 4. Input Validation Patterns

**Research Focus**: Robust input validation for CLI applications

**Validation Requirements** (from spec):
- Task title must not be empty (FR-009)
- Task IDs must exist for update/delete/complete operations (FR-010)
- Task IDs must be valid integers

**Validation Strategy**:

**Title Validation**:
```python
def validate_title(title: str) -> tuple[bool, str]:
    """Returns (is_valid, error_message)"""
    if not title or not title.strip():
        return False, "Error: Task title cannot be empty"
    return True, ""
```

**ID Validation**:
```python
def validate_task_id(id_input: str, tasks: dict) -> tuple[bool, int, str]:
    """Returns (is_valid, task_id, error_message)"""
    try:
        task_id = int(id_input)
    except ValueError:
        return False, 0, "Error: Task ID must be a number"

    if task_id not in tasks:
        return False, 0, f"Error: Task with ID {task_id} not found"

    return True, task_id, ""
```

**Best Practices**:
- Validate at the boundary (CLI layer)
- Return tuple of (success, value, error_message)
- Provide specific error messages indicating what's wrong and how to fix
- Strip whitespace before validation
- Re-prompt on error rather than crashing

---

### 5. Console Output Formatting

**Research Focus**: User-friendly task display formatting

**Requirements**:
- Clear visual separation (FR-012)
- Display ID, title, description, completion status (FR-004)
- Distinguish complete vs incomplete tasks (User Story 2)

**Display Format Decision**:

**Task List Display**:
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

Total: 3 tasks (1 complete, 2 incomplete)
```

**Rationale**:
- Bracketed ID [1] makes ID clearly identifiable
- Indented description separates it from title
- Unicode checkmark/cross (✅/❌) provides visual distinction
- Description only shown if present (handles optional field)
- Summary line provides quick overview
- Empty list message: "No tasks yet. Add one to get started!"

---

## Summary of Resolved Clarifications

| Item | Was | Now |
|------|-----|-----|
| Testing | NEEDS CLARIFICATION | Manual testing only (no automated tests) |

**Technical Context Updated**:
- **Testing**: Manual testing only (no automated test framework)

All other technical context items were already resolved and did not require research.

## Architectural Notes

**Key Design Decisions**:
1. **Separation of Concerns**: Models (Task data), Services (CRUD logic), CLI (UI/menu)
2. **Data Structure**: Dictionary with ID keys for O(1) lookups
3. **Validation**: Early validation at CLI boundary with clear error messages
4. **User Experience**: Clear formatting, visual status indicators, helpful prompts

**No External Dependencies**: All functionality achievable with Python 3.13+ standard library:
- `os` module for console clearing
- Built-in `input()/print()` for I/O
- Built-in `dict` for storage
- Built-in `int()` for type conversion with try/except

**Compliance**: This research confirms the design adheres to all constitutional principles and spec requirements.
