# API Contracts: In-Memory Console Todo Application

## Service Layer Contracts

### TodoService Interface

#### add_todo(title: str, description: str = None) -> Todo
- **Purpose**: Add a new todo with the given title and optional description
- **Input**:
  - title: Non-empty string (required)
  - description: String or None (optional)
- **Output**: Todo object with assigned ID and completion status set to False
- **Errors**: ValueError if title is empty
- **Side Effects**: Increments internal ID counter

#### get_all_todos() -> List[Todo]
- **Purpose**: Retrieve all todos from storage
- **Input**: None
- **Output**: List of all Todo objects in storage
- **Errors**: None
- **Side Effects**: None

#### get_todos_by_status(completed: bool) -> List[Todo]
- **Purpose**: Retrieve todos filtered by completion status
- **Input**: completed: Boolean indicating desired status
- **Output**: List of Todo objects matching the status
- **Errors**: None
- **Side Effects**: None

#### update_todo(todo_id: int, title: str = None, description: str = None) -> Todo
- **Purpose**: Update an existing todo's title and/or description
- **Input**:
  - todo_id: Integer ID of existing todo
  - title: New title string or None
  - description: New description string or None
- **Output**: Updated Todo object
- **Errors**: KeyError if todo_id doesn't exist, ValueError if title is empty
- **Side Effects**: Modifies existing Todo object

#### delete_todo(todo_id: int) -> bool
- **Purpose**: Delete a todo by ID
- **Input**: todo_id: Integer ID of existing todo
- **Output**: Boolean indicating success (True if deleted, False if not found)
- **Errors**: None
- **Side Effects**: Removes Todo object from storage

#### toggle_completion(todo_id: int) -> Todo
- **Purpose**: Toggle the completion status of a todo
- **Input**: todo_id: Integer ID of existing todo
- **Output**: Updated Todo object with toggled completion status
- **Errors**: KeyError if todo_id doesn't exist
- **Side Effects**: Modifies completion status of existing Todo object

## CLI Interface Contracts

### CLI Flow Contract
- **Purpose**: Provide menu-driven interface for todo operations
- **Input**: User selections via console input
- **Output**: Formatted display of todos and operation confirmations
- **Error Handling**: Clear error messages for invalid inputs
- **Navigation**: Continuous loop until user selects exit option