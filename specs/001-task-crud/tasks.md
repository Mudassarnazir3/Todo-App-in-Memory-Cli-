---

description: "Task list for Task CRUD Operations implementation"
---

# Tasks: Task CRUD Operations

**Input**: Design documents from `specs/001-task-crud/`
**Prerequisites**: plan.md (complete), spec.md (complete), data-model.md (complete), contracts/cli-interface.md (complete)

**Tests**: Not requested in feature specification - manual testing only per constitution

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3, US4)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/` at repository root
- Paths use forward slashes for cross-platform compatibility

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create src directory structure with models/, services/, cli/ subdirectories
- [x] T002 Create src/__init__.py to mark as Python package
- [x] T003 [P] Create src/models/__init__.py for models package
- [x] T004 [P] Create src/services/__init__.py for services package
- [x] T005 [P] Create src/cli/__init__.py for CLI package

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T006 Implement validate_title function in src/models/task.py to check non-empty title constraint
- [x] T007 Implement validate_task_id function in src/models/task.py to validate ID format and existence
- [x] T008 Initialize global storage (tasks dict and next_id counter) in src/services/task_service.py
- [x] T009 [P] Implement clear_console function in src/cli/display.py for cross-platform console clearing
- [x] T010 [P] Implement format_task function in src/cli/display.py to format single task with Unicode symbols

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add and View Tasks (Priority: P1) 🎯 MVP

**Goal**: Enable users to add tasks with title/description and view all tasks in a formatted list

**Independent Test**: Launch app, add tasks with "Add Task" option, view with "View Tasks", verify correct display with IDs, titles, descriptions, and completion status

### Implementation for User Story 1

- [x] T011 [P] [US1] Implement add_task function in src/services/task_service.py to create task with auto-generated ID
- [x] T012 [P] [US1] Implement get_all_tasks function in src/services/task_service.py to return all tasks as list
- [x] T013 [US1] Implement display_menu function in src/cli/menu.py to show 6-option menu
- [x] T014 [US1] Implement handle_add_task function in src/cli/menu.py to prompt for title/description and call add_task
- [x] T015 [US1] Implement handle_view_tasks function in src/cli/menu.py to display all tasks using format_task
- [x] T016 [US1] Implement main_loop function in src/cli/menu.py to handle menu selection and routing
- [x] T017 [US1] Create src/main.py entry point that calls main_loop with error handling

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently - users can add and view tasks

---

## Phase 4: User Story 2 - Mark Tasks as Complete (Priority: P2)

**Goal**: Enable users to mark tasks as complete by ID and see visual distinction between complete/incomplete tasks

**Independent Test**: Add a task, select "Mark Complete" with task ID, view tasks to verify ✅ Complete status appears

### Implementation for User Story 2

- [x] T018 [US2] Implement mark_complete function in src/services/task_service.py to update completed flag by ID
- [x] T019 [US2] Implement handle_mark_complete function in src/cli/menu.py to prompt for ID and call mark_complete
- [x] T020 [US2] Update display_menu function in src/cli/menu.py to include "Mark Complete" option routing

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently - users can add, view, and mark tasks complete

---

## Phase 5: User Story 3 - Update Existing Tasks (Priority: P3)

**Goal**: Enable users to update task title and/or description by ID

**Independent Test**: Add a task, select "Update Task" with task ID, change title or description, view tasks to verify changes persist

### Implementation for User Story 3

- [x] T021 [US3] Implement update_task function in src/services/task_service.py to update title/description by ID
- [x] T022 [US3] Implement handle_update_task function in src/cli/menu.py to prompt for ID and new values, with keep-current logic
- [x] T023 [US3] Update display_menu function in src/cli/menu.py to include "Update Task" option routing

**Checkpoint**: At this point, User Stories 1, 2, AND 3 should all work independently - full task management except deletion

---

## Phase 6: User Story 4 - Delete Tasks (Priority: P4)

**Goal**: Enable users to delete tasks by ID

**Independent Test**: Add a task, select "Delete Task" with task ID, view tasks to verify task no longer appears

### Implementation for User Story 4

- [x] T024 [US4] Implement delete_task function in src/services/task_service.py to remove task by ID
- [x] T025 [US4] Implement handle_delete_task function in src/cli/menu.py to prompt for ID and call delete_task
- [x] T026 [US4] Update display_menu function in src/cli/menu.py to include "Delete Task" option routing

**Checkpoint**: All user stories should now be independently functional - complete CRUD operations available

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories and final validation

- [x] T027 [P] Add error handling for KeyboardInterrupt (Ctrl+C) in src/main.py with graceful exit message
- [x] T028 [P] Implement display_success_message function in src/cli/display.py for consistent success formatting
- [x] T029 [P] Implement display_error_message function in src/cli/display.py for consistent error formatting
- [x] T030 Update all handle_* functions in src/cli/menu.py to use display_success_message and display_error_message
- [x] T031 Add exit message "Goodbye! Your tasks will not be saved." in src/cli/menu.py when user selects Exit option
- [x] T032 Add empty task list message "No tasks yet. Add one to get started!" in handle_view_tasks function
- [x] T033 Add docstrings to all functions in src/models/task.py, src/services/task_service.py, src/cli/display.py, src/cli/menu.py
- [x] T034 Run manual testing following quickstart.md test scripts (Basic CRUD, Error Handling, Multi-Task)
- [x] T035 Verify all functional requirements (FR-001 to FR-015) pass using quickstart.md checklist

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-6)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3 → P4)
- **Polish (Phase 7)**: Depends on all user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - Reuses US1's display and menu infrastructure
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - Reuses US1's display and menu infrastructure
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - Reuses US1's display and menu infrastructure

**Note**: User Stories 2-4 reuse menu and display infrastructure from US1, but each is independently testable once US1 is complete.

### Within Each User Story

- Service layer functions before CLI handlers
- Menu handlers before menu routing updates
- All story tasks complete before moving to next priority

### Parallel Opportunities

- All Setup tasks (T003-T005) marked [P] can run in parallel
- Foundational tasks T009-T010 can run in parallel with T006-T008
- Within US1: T011-T012 can run in parallel (different services)
- Polish tasks T027-T029 can run in parallel (different concerns)
- Once Foundational phase completes, different developers can work on different user stories in parallel

---

## Parallel Example: Foundational Phase

```bash
# Launch foundational tasks that can run in parallel:
Task T006: "Implement validate_title in src/models/task.py"
Task T007: "Implement validate_task_id in src/models/task.py"
Task T008: "Initialize storage in src/services/task_service.py"
# AND in parallel:
Task T009: "Implement clear_console in src/cli/display.py"
Task T010: "Implement format_task in src/cli/display.py"
```

---

## Parallel Example: User Story 1

```bash
# After Foundational is complete, launch US1 service tasks in parallel:
Task T011: "Implement add_task in src/services/task_service.py"
Task T012: "Implement get_all_tasks in src/services/task_service.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup (T001-T005)
2. Complete Phase 2: Foundational (T006-T010) - CRITICAL - blocks all stories
3. Complete Phase 3: User Story 1 (T011-T017)
4. **STOP and VALIDATE**: Test User Story 1 independently using quickstart.md
5. If successful, you have a working MVP (add and view tasks)

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 (T011-T017) → Test independently → MVP ready! ✅
3. Add User Story 2 (T018-T020) → Test independently → Completion tracking added
4. Add User Story 3 (T021-T023) → Test independently → Update capability added
5. Add User Story 4 (T024-T026) → Test independently → Full CRUD complete
6. Polish (T027-T035) → Final validation and cleanup
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together (T001-T010)
2. Once Foundational is done:
   - Developer A: User Story 1 (T011-T017) - MUST complete first as it creates menu infrastructure
   - After US1 complete:
     - Developer A: User Story 2 (T018-T020)
     - Developer B: User Story 3 (T021-T023)
     - Developer C: User Story 4 (T024-T026)
3. Stories 2-4 complete and integrate independently
4. Team collaborates on Polish (T027-T035)

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- No automated tests included (manual testing per constitution and spec)
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
- Total tasks: 35 (5 setup, 5 foundational, 7 US1, 3 US2, 3 US3, 3 US4, 9 polish)
- MVP scope: Phases 1-3 only (17 tasks for User Story 1)
- Parallel opportunities: 8 tasks can run in parallel within their phases
