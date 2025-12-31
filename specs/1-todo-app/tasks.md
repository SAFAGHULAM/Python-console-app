---
description: "Task list for Todo In-Memory Python Console Application"
---

# Tasks: Todo In-Memory Python Console Application

**Input**: Design documents from `/specs/1-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure per implementation plan (src/todo_app/, models/, services/, cli/, utils/)
- [x] T002 Initialize Python project with pyproject.toml dependencies
- [ ] T003 [P] Configure linting and formatting tools (if needed)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 Create Todo data model in src/todo_app/models/todo.py
- [x] T005 [P] Create TodoList collection in src/todo_app/models/todo.py
- [x] T006 [P] Setup application entry point in src/main.py
- [x] T007 Create base TodoService in src/todo_app/services/todo_service.py
- [x] T008 Configure error handling and input validation in src/todo_app/utils/input_validator.py
- [x] T009 Setup CLI interface structure in src/todo_app/cli/main.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add Todo (Priority: P1) 🎯 MVP

**Goal**: Users can add new todos with title and description

**Independent Test**: Can be fully tested by running the application and using the add command to create a new todo item. The application should store the item in memory and provide feedback that the item was successfully added.

### Implementation for User Story 1

- [x] T010 [P] [US1] Create Todo model with id, title, description, completed fields in src/todo_app/models/todo.py
- [x] T011 [US1] Implement add_todo method in TodoList class in src/todo_app/models/todo.py
- [x] T012 [US1] Implement add_todo method in TodoService in src/todo_app/services/todo_service.py
- [x] T013 [US1] Add add_todo functionality to CLI interface in src/todo_app/cli/main.py
- [x] T014 [US1] Add input validation for add operation in src/todo_app/utils/input_validator.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View Todos (Priority: P1)

**Goal**: Users can view all their todos with unique IDs and completion status

**Independent Test**: Can be fully tested by adding a few todo items and then using the view command. The application should display all stored todos with their unique IDs and completion status indicators.

### Implementation for User Story 2

- [x] T015 [P] [US2] Implement get_all_todos method in TodoList class in src/todo_app/models/todo.py
- [x] T016 [US2] Implement view_todos method in TodoService in src/todo_app/services/todo_service.py
- [x] T017 [US2] Add view_todos functionality to CLI interface in src/todo_app/cli/main.py
- [x] T018 [US2] Format display output with ID, title, description, and completion status

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Mark Todo Complete/Incomplete (Priority: P2)

**Goal**: Users can mark their todos as complete or incomplete

**Independent Test**: Can be fully tested by adding a todo item and then using the mark complete/incomplete command. The application should update the completion status in memory and provide feedback.

### Implementation for User Story 3

- [x] T019 [P] [US3] Implement mark_complete/mark_incomplete methods in TodoList class in src/todo_app/models/todo.py
- [x] T020 [US3] Implement mark_complete/mark_incomplete methods in TodoService in src/todo_app/services/todo_service.py
- [x] T021 [US3] Add mark status functionality to CLI interface in src/todo_app/cli/main.py
- [x] T022 [US3] Add validation to ensure todo exists before marking status

**Checkpoint**: All user stories 1, 2, and 3 should now be independently functional

---

## Phase 6: User Story 4 - Update Todo (Priority: P2)

**Goal**: Users can update the title and/or description of an existing todo

**Independent Test**: Can be fully tested by adding a todo item and then using the update command with a new title and/or description. The application should update the item in memory and provide feedback.

### Implementation for User Story 4

- [x] T023 [P] [US4] Implement update_todo method in TodoList class in src/todo_app/models/todo.py
- [x] T024 [US4] Implement update_todo method in TodoService in src/todo_app/services/todo_service.py
- [x] T025 [US4] Add update_todo functionality to CLI interface in src/todo_app/cli/main.py
- [x] T026 [US4] Add validation to ensure todo exists before updating

**Checkpoint**: All user stories 1, 2, 3, and 4 should now be independently functional

---

## Phase 7: User Story 5 - Delete Todo (Priority: P2)

**Goal**: Users can delete a todo by its ID

**Independent Test**: Can be fully tested by adding a todo item and then using the delete command with its ID. The application should remove the item from memory and provide feedback.

### Implementation for User Story 5

- [x] T027 [P] [US5] Implement delete_todo method in TodoList class in src/todo_app/models/todo.py
- [x] T028 [US5] Implement delete_todo method in TodoService in src/todo_app/services/todo_service.py
- [x] T029 [US5] Add delete_todo functionality to CLI interface in src/todo_app/cli/main.py
- [x] T030 [US5] Add confirmation prompt and validation to ensure todo exists before deleting

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T031 [P] Documentation updates in README.md
- [x] T032 Code cleanup and refactoring with proper docstrings
- [x] T033 Input validation across all operations in src/todo_app/utils/input_validator.py
- [x] T034 Error handling and graceful failure in all operations
- [x] T035 [P] Setup pyproject.toml for package management
- [x] T036 Run quickstart validation

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 5 (P5)**: Can start after Foundational (Phase 2) - No dependencies on other stories

### Within Each User Story

- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- Different user stories can be worked on in parallel by different team members

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- All tasks marked [x] have been completed as part of the implementation