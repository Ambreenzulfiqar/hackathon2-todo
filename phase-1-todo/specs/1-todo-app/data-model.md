# Data Model: In-Memory Console Todo Application

## Todo Entity

### Properties
- `id` (int): Unique identifier for the todo item (auto-generated)
- `title` (str): Title of the todo item (required, non-empty)
- `description` (str): Optional description of the todo item (nullable, defaults to None)
- `completed` (bool): Completion status (default: False)

### Validation Rules
- `id`: Must be unique within the application session, auto-generated
- `title`: Must be a non-empty string (length > 0)
- `description`: Can be None or a string of any length
- `completed`: Must be a boolean value (True/False)

### State Transitions
- `completed` can transition from False to True (mark complete)
- `completed` can transition from True to False (mark incomplete)

## In-Memory Storage Structure

### Storage Type
- Python dictionary with integer keys and Todo object values

### Structure
```
{
  1: Todo(id=1, title="Sample task", description="Sample description", completed=False),
  2: Todo(id=2, title="Another task", description=None, completed=True),
  ...
}
```

### Operations
- Add: Insert new Todo object with unique ID key
- Retrieve: Access Todo object by ID key (O(1) time complexity)
- Update: Modify existing Todo object by ID key
- Delete: Remove Todo object by ID key
- List: Iterate through all values to get all Todo objects

## Relationships
- No relationships needed as this is a simple todo application with independent items