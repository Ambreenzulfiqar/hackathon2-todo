from typing import List, Optional
from app.models.todo import Todo, InMemoryStorage


class TodoService:
    """
    Service layer for todo operations.
    """
    def __init__(self):
        self.storage = InMemoryStorage()

    def add_todo(self, title: str, description: str = None) -> Todo:
        """
        Add a new todo with the given title and optional description.
        """
        if not title or not title.strip():
            raise ValueError("Title must be a non-empty string")

        todo_id = self.storage.get_next_id()
        todo = Todo(id=todo_id, title=title.strip(), description=description, completed=False)
        return self.storage.add_todo(todo)

    def get_all_todos(self) -> List[Todo]:
        """
        Retrieve all todos from storage.
        """
        todos_dict = self.storage.get_all_todos()
        return list(todos_dict.values())

    def get_todos_by_status(self, completed: bool) -> List[Todo]:
        """
        Retrieve todos filtered by completion status.
        """
        all_todos = self.get_all_todos()
        return [todo for todo in all_todos if todo.completed == completed]

    def update_todo(self, todo_id: int, title: str = None, description: str = None) -> Optional[Todo]:
        """
        Update an existing todo's title and/or description.
        """
        existing_todo = self.storage.get_todo(todo_id)
        if not existing_todo:
            return None

        # Use existing values if new values are not provided
        updated_title = title if title is not None else existing_todo.title
        updated_description = description if description is not None else existing_todo.description

        # Validate title if it's being updated
        if title is not None and (not title or not title.strip()):
            raise ValueError("Title must be a non-empty string")

        updated_todo = Todo(
            id=existing_todo.id,
            title=updated_title.strip() if title is not None else existing_todo.title,
            description=updated_description,
            completed=existing_todo.completed
        )

        return self.storage.update_todo(todo_id, updated_todo)

    def delete_todo(self, todo_id: int) -> bool:
        """
        Delete a todo by ID, return success status.
        """
        return self.storage.delete_todo(todo_id)

    def toggle_completion(self, todo_id: int) -> Optional[Todo]:
        """
        Toggle the completion status of a todo.
        """
        existing_todo = self.storage.get_todo(todo_id)
        if not existing_todo:
            return None

        updated_todo = Todo(
            id=existing_todo.id,
            title=existing_todo.title,
            description=existing_todo.description,
            completed=not existing_todo.completed
        )

        return self.storage.update_todo(todo_id, updated_todo)