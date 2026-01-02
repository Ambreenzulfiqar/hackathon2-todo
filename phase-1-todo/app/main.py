from app.services.todo_service import TodoService
from app.cli.cli_interface import CLIInterface


def main():
    """
    Main entry point for the todo application.
    """
    # Initialize the service and CLI interface
    todo_service = TodoService()
    cli_interface = CLIInterface(todo_service)

    # Run the application
    cli_interface.run()


if __name__ == "__main__":
    main()