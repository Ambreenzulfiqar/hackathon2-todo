# Quickstart Guide: In-Memory Console Todo Application

## Prerequisites

- Python 3.13 or higher
- UV package manager installed

## Setup Instructions

1. **Clone or access the project directory**
   ```bash
   # Navigate to your project directory
   cd path/to/todo-app
   ```

2. **Install dependencies using UV**
   ```bash
   uv sync
   ```

   Or if you prefer to install directly:
   ```bash
   pip install -e .
   ```

3. **Verify the installation**
   ```bash
   python -c "import sys; print(sys.version)"
   ```

## Running the Application

1. **Start the application**
   ```bash
   python -m app.main
   ```

2. **The application will display a menu with the following options**:
   ```
   --- Todo Application ---
   1. Add Todo
   2. View Todos
   3. Update Todo
   4. Delete Todo
   5. Mark Todo Complete
   6. Exit
   ```

## Basic Usage

### Adding a Todo
1. Select option 1 from the menu
2. Enter the title when prompted
3. Optionally enter a description when prompted
4. The system will confirm with the assigned ID

### Viewing Todos
1. Select option 2 from the menu
2. Choose to view all todos, completed todos, or incomplete todos
3. Todos will be displayed in a formatted list

### Updating a Todo
1. Select option 3 from the menu
2. Enter the ID of the todo you want to update
3. Enter the new title (or press Enter to keep the current title)
4. Enter the new description (or press Enter to keep the current description)

### Deleting a Todo
1. Select option 4 from the menu
2. Enter the ID of the todo you want to delete
3. The system will confirm the deletion

### Marking a Todo Complete/Incomplete
1. Select option 5 from the menu
2. Enter the ID of the todo you want to toggle
3. The system will confirm the status change

### Exiting the Application
1. Select option 6 from the menu
2. The application will terminate (note: all data will be lost as it's in-memory only)

## Important Notes

- **Data Persistence**: This is an in-memory application, so all data will be lost when the application exits
- **Validation**: The application validates inputs and will prompt again if invalid data is entered
- **Error Handling**: The application handles invalid IDs and other errors gracefully without crashing

## Troubleshooting

### Common Issues

**Python version not supported**
- Ensure you're using Python 3.13 or higher
- Check with: `python --version`

**Module not found error**
- Make sure you're running from the project root directory
- Ensure you've installed dependencies with `uv sync`

**Application crashes**
- Verify all inputs match expected types
- Report any unexpected crashes as potential bugs

## Development Setup (for contributors)

1. **For development, install in editable mode**:
   ```bash
   uv sync --dev
   ```

2. **Run tests** (if available):
   ```bash
   pytest
   ```

3. **Code formatting** (if black is configured):
   ```bash
   black .
   ```

## Next Steps

After successfully running the application, you can:
- Explore the different functionality
- Review the source code in the `app/` directory
- Look at the tests in the `tests/` directory
- Modify the configuration in `pyproject.toml` if needed