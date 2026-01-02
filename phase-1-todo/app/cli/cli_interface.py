from typing import Optional
from app.services.todo_service import TodoService


class CLIInterface:
    """
    Console interface for the todo application.
    """
    def __init__(self, todo_service: TodoService):
        self.todo_service = todo_service

    def display_menu(self):
        """Display the main menu options."""
        print("\n--- Todo Application ---")
        print("1. Add Todo")
        print("2. View Todos")
        print("3. Update Todo")
        print("4. Delete Todo")
        print("5. Mark Todo Complete")
        print("6. Exit")
        print("------------------------")

    def get_user_choice(self) -> str:
        """Get and validate user's menu choice."""
        try:
            choice = input("Enter your choice (1-6): ").strip()
            if choice in ["1", "2", "3", "4", "5", "6"]:
                return choice
            else:
                print("Invalid choice. Please enter a number between 1 and 6.")
                return self.get_user_choice()
        except (EOFError, KeyboardInterrupt):
            return "6"  # Treat as exit

    def add_todo(self):
        """Add a new todo."""
        try:
            title = input("Enter todo title: ").strip()
            if not title:
                print("Title cannot be empty.")
                return

            description = input("Enter todo description (optional, press Enter to skip): ").strip()
            if not description:  # If description is empty, set to None
                description = None

            todo = self.todo_service.add_todo(title, description)
            print(f"Todo added successfully with ID: {todo.id}")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An error occurred while adding todo: {e}")

    def view_todos(self):
        """View todos with filtering options."""
        try:
            print("\nFilter options:")
            print("1. All todos")
            print("2. Completed todos")
            print("3. Incomplete todos")

            filter_choice = input("Choose filter (1-3): ").strip()

            if filter_choice == "1":
                todos = self.todo_service.get_all_todos()
                print("\nAll Todos:")
            elif filter_choice == "2":
                todos = self.todo_service.get_todos_by_status(completed=True)
                print("\nCompleted Todos:")
            elif filter_choice == "3":
                todos = self.todo_service.get_todos_by_status(completed=False)
                print("\nIncomplete Todos:")
            else:
                print("Invalid filter choice. Showing all todos.")
                todos = self.todo_service.get_all_todos()

            if not todos:
                print("No todos found.")
            else:
                for todo in todos:
                    status = "✓" if todo.completed else "○"
                    print(f"[{status}] ID: {todo.id} | Title: {todo.title}")
                    if todo.description:
                        print(f"    Description: {todo.description}")
                    print()
        except Exception as e:
            print(f"An error occurred while viewing todos: {e}")

    def update_todo(self):
        """Update an existing todo."""
        try:
            todo_id_str = input("Enter todo ID to update: ").strip()
            if not todo_id_str.isdigit():
                print("Invalid ID. Please enter a number.")
                return

            todo_id = int(todo_id_str)
            existing_todo = self.todo_service.get_all_todos()
            existing_todo_dict = {todo.id: todo for todo in existing_todo}

            if todo_id not in existing_todo_dict:
                print(f"Todo with ID {todo_id} not found.")
                return

            current_todo = existing_todo_dict[todo_id]
            print(f"Current title: {current_todo.title}")
            new_title = input(f"Enter new title (press Enter to keep '{current_todo.title}'): ").strip()

            print(f"Current description: {current_todo.description or 'None'}")
            new_description = input(f"Enter new description (press Enter to keep current, 'None' to clear): ").strip()

            # If user pressed Enter without typing anything, keep the current value
            if not new_title:
                new_title = None  # Will keep the current title in the service
            else:
                new_title = new_title

            if new_description == "":  # User pressed Enter
                new_description = None  # Will keep the current description in the service
            elif new_description.lower() == "none":
                new_description = None  # User explicitly wants to clear the description
            else:
                new_description = new_description

            updated_todo = self.todo_service.update_todo(todo_id, new_title, new_description)
            if updated_todo:
                print(f"Todo {todo_id} updated successfully.")
            else:
                print(f"Failed to update todo {todo_id}.")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An error occurred while updating todo: {e}")

    def delete_todo(self):
        """Delete a todo."""
        try:
            todo_id_str = input("Enter todo ID to delete: ").strip()
            if not todo_id_str.isdigit():
                print("Invalid ID. Please enter a number.")
                return

            todo_id = int(todo_id_str)
            # Confirm deletion
            existing_todos = {todo.id: todo for todo in self.todo_service.get_all_todos()}
            if todo_id not in existing_todos:
                print(f"Todo with ID {todo_id} not found.")
                return

            confirm = input(f"Are you sure you want to delete todo '{existing_todos[todo_id].title}'? (y/N): ").strip().lower()
            if confirm in ['y', 'yes']:
                success = self.todo_service.delete_todo(todo_id)
                if success:
                    print(f"Todo {todo_id} deleted successfully.")
                else:
                    print(f"Failed to delete todo {todo_id}.")
            else:
                print("Deletion cancelled.")
        except Exception as e:
            print(f"An error occurred while deleting todo: {e}")

    def toggle_completion(self):
        """Toggle completion status of a todo."""
        try:
            todo_id_str = input("Enter todo ID to mark complete/incomplete: ").strip()
            if not todo_id_str.isdigit():
                print("Invalid ID. Please enter a number.")
                return

            todo_id = int(todo_id_str)
            existing_todos = {todo.id: todo for todo in self.todo_service.get_all_todos()}
            if todo_id not in existing_todos:
                print(f"Todo with ID {todo_id} not found.")
                return

            current_status = existing_todos[todo_id].completed
            updated_todo = self.todo_service.toggle_completion(todo_id)
            if updated_todo:
                new_status = "completed" if updated_todo.completed else "incomplete"
                print(f"Todo {todo_id} marked as {new_status}.")
            else:
                print(f"Failed to update todo {todo_id} status.")
        except Exception as e:
            print(f"An error occurred while toggling completion: {e}")

    def run(self):
        """Run the main application loop."""
        print("Welcome to the Todo Application!")
        while True:
            self.display_menu()
            choice = self.get_user_choice()

            if choice == "1":
                self.add_todo()
            elif choice == "2":
                self.view_todos()
            elif choice == "3":
                self.update_todo()
            elif choice == "4":
                self.delete_todo()
            elif choice == "5":
                self.toggle_completion()
            elif choice == "6":
                print("Thank you for using the Todo Application. Goodbye!")
                break