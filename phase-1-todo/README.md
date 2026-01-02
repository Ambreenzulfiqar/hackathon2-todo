# In-Memory Console Todo Application

A simple, command-line based todo application that allows users to manage their tasks efficiently without requiring any external storage or complex setup. The application provides basic CRUD functionality for todo items through a console interface, with all data stored in memory for the duration of the session.

## Features

- Add new todo items with title and optional description
- View all todos with ID, title, and completion status
- Update existing todo title and description
- Delete todos by ID
- Mark todos as complete/incomplete
- Filter view by completion status (all/completed/incomplete)

## Prerequisites

- Python 3.13 or higher
- UV package manager

## Setup

1. Clone the repository
2. Navigate to project directory
3. Install dependencies using UV:
   ```bash
   uv sync
   ```
4. Run the application:
   ```bash
   python -m app.main
   ```

## Usage

The application presents a menu-driven interface with the following options:

1. **Add Todo**: Prompts user for title and optional description
2. **View Todos**: Shows all todos with options to filter (all/completed/incomplete)
3. **Update Todo**: Prompts for ID, then allows updating title/description
4. **Delete Todo**: Prompts for ID and confirms deletion
5. **Mark Complete**: Prompts for ID and toggles completion status
6. **Exit**: Exits the application (data is lost on exit)

## Example Workflow

1. Start the application with `python -m app.main`
2. Choose option 1 to add a new todo
3. Enter a title (e.g., "Buy groceries") and optional description
4. Choose option 2 to view all todos
5. Choose option 5 to mark a todo as complete
6. Choose option 6 to exit

## Architecture

The application follows a layered architecture with clear separation of concerns:

1. **CLI Interface Layer**: Handles user input/output and command parsing
2. **Service Layer**: Contains business logic for todo operations
3. **Model Layer**: Defines data structures and validation rules
4. **In-Memory Storage**: Simple data storage using Python dictionaries

## Data Model

Each todo item has:
- `id` (int): Unique identifier (auto-generated)
- `title` (str): Title of the todo (required, non-empty)
- `description` (str): Optional description (nullable)
- `completed` (bool): Completion status (default: False)

## Important Notes

- **Data Persistence**: This is an in-memory application, so all data will be lost when the application exits
- **Validation**: The application validates inputs and will prompt again if invalid data is entered
- **Error Handling**: The application handles invalid IDs and other errors gracefully without crashing