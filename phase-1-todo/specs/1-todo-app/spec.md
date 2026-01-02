# Specification: In-Memory Console Todo Application (Phase I)

## 📌 Problem Statement

Users need a simple, command-line based todo application that allows them to manage their tasks efficiently without requiring any external storage or complex setup. The application should provide basic CRUD functionality for todo items through a console interface, with all data stored in memory for the duration of the session.

## 🎯 Goals & Non-Goals

### Goals
- Implement a console-based todo application with basic CRUD operations
- Store all data in memory without persistence to files or databases
- Provide a clean, intuitive command-line interface
- Support essential todo management features: add, view, update, delete, and mark complete
- Ensure clean separation of concerns between UI, business logic, and data models
- Implement graceful error handling for invalid inputs

### Non-Goals
- File system persistence or database integration
- Web UI or graphical interface
- Network connectivity or external API integration
- User authentication or multi-user support
- Advanced features like task categorization, due dates, or priorities beyond Phase I scope

## 📐 System Architecture Overview

The application follows a layered architecture with clear separation of concerns:

1. **CLI Interface Layer**: Handles user input/output and command parsing
2. **Service Layer**: Contains business logic for todo operations
3. **Model Layer**: Defines data structures and validation rules
4. **In-Memory Storage**: Simple data storage using Python dictionaries/lists

The architecture ensures that each layer has a single responsibility and communicates through well-defined interfaces.

## 🧱 Data Model Specification

### Todo Entity
Each todo item is represented as a dictionary with the following properties:

- `id` (int): Unique identifier for the todo item (auto-generated)
- `title` (str): Title of the todo item (required, non-empty)
- `description` (str): Optional description of the todo item (nullable)
- `completed` (bool): Completion status (default: False)

### Storage Structure
The application uses a dictionary to store todos in memory:
- Key: Integer ID
- Value: Todo dictionary as defined above

### Validation Rules
- Title must be a non-empty string
- ID must be unique within the application session
- Description can be null or a string of any length
- Completed status is a boolean value

## 🔁 User Interaction Flow (CLI)

The application presents a menu-driven interface with the following options:

1. **Add Todo**: Prompts user for title and optional description
2. **View Todos**: Shows all todos with options to filter (all/completed/incomplete)
3. **Update Todo**: Prompts for ID, then allows updating title/description
4. **Delete Todo**: Prompts for ID and confirms deletion
5. **Mark Complete**: Prompts for ID and toggles completion status
6. **Exit**: Exits the application (data is lost on exit)

The flow is continuous until the user selects the Exit option, with error handling for invalid inputs and menu choices.

## 📋 Functional Requirements (Detailed)

### FR-1: Add Todo
- **Requirement**: The system shall allow users to add a new todo item
- **Input**: Title (required), Description (optional)
- **Processing**: Generate unique ID, set completion status to False, store in memory
- **Output**: Confirmation message with assigned ID
- **Error Handling**: Reject empty titles, display appropriate error message

### FR-2: View Todos
- **Requirement**: The system shall display all todo items with filtering options
- **Input**: Filter selection (all/completed/incomplete)
- **Processing**: Retrieve todos from memory, apply filter if specified
- **Output**: Formatted list showing ID, title, and completion status
- **Error Handling**: Handle case when no todos exist

### FR-3: Update Todo
- **Requirement**: The system shall allow users to update title and description of existing todos
- **Input**: Todo ID, new title (optional), new description (optional)
- **Processing**: Validate ID exists, update specified fields
- **Output**: Confirmation of update
- **Error Handling**: Handle invalid IDs gracefully with appropriate message

### FR-4: Delete Todo
- **Requirement**: The system shall allow users to delete a todo by ID
- **Input**: Todo ID
- **Processing**: Validate ID exists, remove from storage
- **Output**: Confirmation of deletion
- **Error Handling**: Handle invalid IDs gracefully with appropriate message

### FR-5: Mark Todo Complete
- **Requirement**: The system shall allow users to toggle completion status of a todo
- **Input**: Todo ID
- **Processing**: Validate ID exists, toggle completion status
- **Output**: Confirmation of status change
- **Error Handling**: Handle invalid IDs gracefully with appropriate message

### FR-6: CLI Menu Navigation
- **Requirement**: The system shall provide an intuitive menu interface
- **Input**: Menu option selection (1-6)
- **Processing**: Route to appropriate functionality
- **Output**: Relevant prompts and results
- **Error Handling**: Handle invalid menu selections gracefully

## ⚙️ Non-Functional Requirements

### Performance Requirements
- Response time: All operations should complete within 1 second
- Concurrency: Support single user interaction (console-based)

### Reliability Requirements
- Error handling: All invalid inputs should be handled gracefully without crashing
- Data integrity: Maintain consistency of in-memory data during operations

### Usability Requirements
- Interface: Clear prompts and readable output formatting
- Navigation: Intuitive menu system with numbered options
- Feedback: Clear confirmation messages for all operations

### Security Requirements
- Data protection: No sensitive data stored, no external persistence
- Input validation: All user inputs validated to prevent errors

### Maintainability Requirements
- Code structure: Clean separation of concerns between layers
- Documentation: Clear code comments and function documentation
- Testing: All functions should be testable independently

## 🗂️ Project Structure Specification

```
todo-app/
├── app/
│   ├── __init__.py
│   ├── main.py                 # Entry point and CLI interface
│   ├── models/
│   │   ├── __init__.py
│   │   └── todo.py            # Todo data model and validation
│   ├── services/
│   │   ├── __init__.py
│   │   └── todo_service.py    # Business logic for todo operations
│   └── cli/
│       ├── __init__.py
│       └── cli_interface.py   # Console interface and menu handling
├── tests/
│   ├── __init__.py
│   ├── test_models/
│   ├── test_services/
│   └── test_cli/
├── pyproject.toml             # Project dependencies and metadata
└── README.md                  # Project documentation
```

## 🧪 Acceptance Criteria

### Core Functionality
- [ ] Users can add a new todo with title and optional description
- [ ] Users can view all todos with ID, title, and completion status
- [ ] Users can filter view by completion status (all/completed/incomplete)
- [ ] Users can update existing todo title and description
- [ ] Users can delete a todo by ID
- [ ] Users can mark a todo as complete/incomplete
- [ ] All operations provide appropriate user feedback

### Error Handling
- [ ] Invalid menu selections are handled gracefully
- [ ] Non-existent todo IDs are handled gracefully in update/delete/mark operations
- [ ] Empty titles are rejected during todo creation
- [ ] Clear error messages are provided for all error conditions

### User Experience
- [ ] Clear menu options are displayed at startup
- [ ] All prompts are user-friendly and self-explanatory
- [ ] Operation confirmations are provided after successful actions
- [ ] The application continues running until user explicitly exits

## 🛠️ Implementation Plan (High Level)

### Phase 1: Foundation
1. Set up project structure with proper package organization
2. Implement data models with validation
3. Create in-memory storage mechanism
4. Set up basic CLI interface with menu

### Phase 2: Core Features
1. Implement add todo functionality
2. Implement view todos functionality with filtering
3. Implement update todo functionality
4. Implement delete todo functionality
5. Implement mark complete functionality

### Phase 3: Quality Assurance
1. Add comprehensive error handling
2. Implement user feedback and confirmation messages
3. Add input validation across all functions
4. Conduct testing of all functionality

## 🧩 Task Breakdown (Agent-Executable)

### Task 1: Project Setup
- Create project directory structure as specified
- Initialize pyproject.toml with Python 3.13+ requirements
- Set up basic package structure with __init__.py files

### Task 2: Data Models Implementation
- Implement Todo class with id, title, description, and completed properties
- Add validation methods for Todo data integrity
- Create in-memory storage using dictionary

### Task 3: Service Layer Implementation
- Implement TodoService class with methods for all CRUD operations
- Add error handling for invalid operations
- Ensure proper validation in all service methods

### Task 4: CLI Interface Implementation
- Create CLI interface with menu display
- Implement input handling for all menu options
- Add formatting for todo display

### Task 5: Integration and Testing
- Connect CLI interface to service layer
- Test all functionality end-to-end
- Add comprehensive error handling

### Task 6: User Experience Refinement
- Improve prompt clarity and user feedback
- Add confirmation messages for operations
- Ensure consistent formatting across all outputs