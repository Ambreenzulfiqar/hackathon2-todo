from dataclasses import dataclass
from typing import Optional, Dict


@dataclass
class Todo:
    """
    Represents a todo item with id, title, description, and completion status.
    """
    id: int
    title: str
    description: Optional[str] = None
    completed: bool = False

    def __post_init__(self):
        """Validate the todo after initialization."""
        if not isinstance(self.title, str) or not self.title.strip():
            raise ValueError("Title must be a non-empty string")


class InMemoryStorage:
    """
    In-memory storage for todos using a dictionary.
    """
    def __init__(self):
        self._todos: Dict[int, Todo] = {}
        self._next_id = 1

    def add_todo(self, todo: Todo) -> Todo:
        """Add a todo to storage."""
        self._todos[todo.id] = todo
        return todo

    def get_todo(self, todo_id: int) -> Optional[Todo]:
        """Get a todo by ID."""
        return self._todos.get(todo_id)

    def get_all_todos(self) -> Dict[int, Todo]:
        """Get all todos."""
        return self._todos.copy()

    def update_todo(self, todo_id: int, todo: Todo) -> Optional[Todo]:
        """Update a todo."""
        if todo_id in self._todos:
            self._todos[todo_id] = todo
            return todo
        return None

    def delete_todo(self, todo_id: int) -> bool:
        """Delete a todo by ID."""
        if todo_id in self._todos:
            del self._todos[todo_id]
            return True
        return False

    def get_next_id(self) -> int:
        """Get the next available ID and increment the counter."""
        current_id = self._next_id
        self._next_id += 1
        return current_id