# Tasks: In-Memory Console Todo Application (Phase I)

## Feature Overview

A console-based todo application that manages todo items in memory with basic CRUD operations. The application follows a layered architecture with clear separation of concerns between CLI interface, service layer, and data models.

## Implementation Strategy

Implement the application using an MVP-first approach with incremental delivery:
- MVP: Basic add/view functionality (US1 from spec)
- Incremental: Add update, delete, and mark complete features
- Final: Polish and comprehensive error handling

## Phase 1: Setup

Setup tasks to initialize the project structure and dependencies.

- [X] T001 Create project directory structure per specification: app/, app/models/, app/services/, app/cli/, tests/, tests/test_models/, tests/test_services/, tests/test_cli/
- [X] T002 Create __init__.py files in all package directories: app/__init__.py, app/models/__init__.py, app/services/__init__.py, app/cli/__init__.py, tests/__init__.py, tests/test_models/__init__.py, tests/test_services/__init__.py, tests/test_cli/__init__.py
- [X] T003 Create pyproject.toml with Python 3.13+ requirement and basic project metadata
- [X] T004 Create README.md with project description and setup instructions

## Phase 2: Foundational

Foundational tasks that all user stories depend on.

- [X] T005 [P] Create Todo class in app/models/todo.py with id, title, description, and completed properties
- [X] T006 [P] Implement validation for Todo class (title must be non-empty string)
- [X] T007 [P] Create in-memory storage mechanism in app/models/todo.py using dictionary
- [X] T008 [P] Create TodoService class in app/services/todo_service.py with skeleton methods
- [X] T009 [P] Create CLI interface skeleton in app/cli/cli_interface.py
- [X] T010 [P] Create main entry point in app/main.py with basic menu structure

## Phase 3: [US1] Add Todo Functionality

Implement the ability for users to add new todo items with title and optional description.

- [X] T011 [US1] Implement add_todo method in TodoService with title validation
- [X] T012 [US1] Implement ID auto-generation in TodoService
- [X] T013 [US1] Create CLI function for adding todo in app/cli/cli_interface.py
- [X] T014 [US1] Connect CLI add function to service layer in app/main.py
- [X] T015 [US1] Implement error handling for empty titles in add functionality
- [X] T016 [US1] Add user feedback for successful todo creation

**Independent Test Criteria for US1**: Users can add a new todo with title and optional description, receiving confirmation with assigned ID.

## Phase 4: [US2] View Todos Functionality

Implement the ability for users to view all todos with ID, title, and completion status, including filtering options.

- [X] T017 [US2] Implement get_all_todos method in TodoService
- [X] T018 [US2] Implement get_todos_by_status method in TodoService
- [X] T019 [US2] Create CLI function for viewing todos in app/cli/cli_interface.py
- [X] T020 [US2] Implement menu option for viewing todos in app/main.py
- [X] T021 [US2] Create formatted display for todos in CLI interface
- [X] T022 [US2] Implement filtering options (all/completed/incomplete) in CLI

**Independent Test Criteria for US2**: Users can view all todos with ID, title, and completion status, and can filter by completion status.

## Phase 5: [US3] Update Todo Functionality

Implement the ability for users to update existing todo title and description.

- [X] T023 [US3] Implement update_todo method in TodoService with validation
- [X] T024 [US3] Create CLI function for updating todos in app/cli/cli_interface.py
- [X] T025 [US3] Implement menu option for updating todos in app/main.py
- [X] T026 [US3] Add error handling for invalid todo IDs in update functionality
- [X] T027 [US3] Add user feedback for successful todo updates

**Independent Test Criteria for US3**: Users can update existing todo title and description by providing the todo ID.

## Phase 6: [US4] Delete Todo Functionality

Implement the ability for users to delete a todo by ID.

- [X] T028 [US4] Implement delete_todo method in TodoService
- [X] T029 [US4] Create CLI function for deleting todos in app/cli/cli_interface.py
- [X] T030 [US4] Implement menu option for deleting todos in app/main.py
- [X] T031 [US4] Add error handling for invalid todo IDs in delete functionality
- [X] T032 [US4] Add user confirmation for deletion in CLI interface

**Independent Test Criteria for US4**: Users can delete a todo by providing the todo ID, with appropriate confirmation and feedback.

## Phase 7: [US5] Mark Todo Complete Functionality

Implement the ability for users to toggle completion status of a todo.

- [X] T033 [US5] Implement toggle_completion method in TodoService
- [X] T034 [US5] Create CLI function for marking todos complete in app/cli/cli_interface.py
- [X] T035 [US5] Implement menu option for marking todos complete in app/main.py
- [X] T036 [US5] Add error handling for invalid todo IDs in toggle functionality
- [X] T037 [US5] Add user feedback for successful status changes

**Independent Test Criteria for US5**: Users can mark a todo as complete/incomplete by providing the todo ID, with confirmation of status change.

## Phase 8: [US6] CLI Menu Navigation

Implement the complete menu-driven interface with proper navigation and error handling.

- [X] T038 [US6] Implement complete main menu with all options (1-6) in app/main.py
- [X] T039 [US6] Add error handling for invalid menu selections
- [X] T040 [US6] Implement continuous loop until user selects exit option
- [X] T041 [US6] Add graceful exit functionality
- [X] T042 [US6] Implement clear prompts and user-friendly messages

**Independent Test Criteria for US6**: Users can navigate the menu system with numbered options and receive appropriate feedback for all interactions.

## Phase 9: Polish & Cross-Cutting Concerns

Final implementation tasks to ensure quality and consistency across the application.

- [X] T043 Add comprehensive error handling throughout the application
- [X] T044 Implement consistent formatting across all CLI outputs
- [X] T045 Add input validation for all user inputs
- [X] T046 Improve user feedback and confirmation messages
- [X] T047 Add docstrings to all functions and classes
- [X] T048 Test end-to-end functionality of all features
- [X] T049 Validate all acceptance criteria from the specification
- [X] T050 Update README.md with usage instructions

## Dependencies

- US3 (Update) depends on US1 (Add) - need todos to exist before they can be updated
- US4 (Delete) depends on US1 (Add) - need todos to exist before they can be deleted
- US5 (Mark Complete) depends on US1 (Add) - need todos to exist before they can be marked complete
- US6 (Menu Navigation) is independent but integrates all other user stories

## Parallel Execution Examples

- T005-T009 can run in parallel as they create different components (models, services, CLI)
- US3 (Update), US4 (Delete), and US5 (Mark Complete) can be developed in parallel after US1 (Add) is implemented
- Documentation tasks (T047, T050) can be done in parallel with implementation tasks

## MVP Scope

The MVP includes:
- Phase 1: Setup tasks (T001-T004)
- Phase 2: Foundational tasks (T005-T010)
- Phase 3: Add Todo functionality (T011-T016)
- Phase 4: View Todos functionality (T017-T022)

This provides core functionality for adding and viewing todos, which represents the essential value proposition of the application.