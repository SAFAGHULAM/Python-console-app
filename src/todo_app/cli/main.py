"""
Main CLI interface for the todo console application.

This module provides the command-line interface for users
to interact with the todo application.
"""

from typing import Optional
from todo_app.services.todo_service import TodoService
from todo_app.utils.input_validator import (
    validate_todo_title,
    validate_todo_id,
    convert_to_int,
    is_valid_menu_choice
)


class TodoCLI:
    """
    Command-line interface for the todo application.
    """

    def __init__(self):
        """
        Initialize the CLI with a todo service.
        """
        self.service = TodoService()

    def display_menu(self):
        """
        Display the main menu options to the user.
        """
        print("\n" + "="*50)
        print("           TODO APPLICATION")
        print("="*50)
        print("1. Add a new todo")
        print("2. View all todos")
        print("3. Update a todo")
        print("4. Delete a todo")
        print("5. Mark todo as complete/incomplete")
        print("6. Exit")
        print("="*50)

    def get_user_choice(self) -> int:
        """
        Get and validate the user's menu choice.

        Returns:
            int: The user's menu choice
        """
        while True:
            choice = input("Enter your choice (1-6): ").strip()
            if is_valid_menu_choice(choice, 1, 6):
                return int(choice)
            else:
                print("Invalid choice. Please enter a number between 1 and 6.")

    def add_todo(self):
        """
        Handle adding a new todo.
        """
        print("\n--- Add New Todo ---")
        title = input("Enter title: ").strip()

        if not validate_todo_title(title):
            print("Error: Title cannot be empty.")
            return

        description = input("Enter description (optional, press Enter to skip): ").strip()

        try:
            todo = self.service.add_todo(title, description)
            print(f"Todo added successfully with ID: {todo.id}")
        except ValueError as e:
            print(f"Error: {e}")

    def view_todos(self):
        """
        Handle viewing all todos.
        """
        print("\n--- All Todos ---")
        todos = self.service.view_todos()

        if not todos:
            print("No todos found.")
            return

        for todo in todos:
            status = "✓" if todo.completed else "○"
            print(f"[{status}] ID: {todo.id} | Title: {todo.title}")
            if todo.description:
                print(f"    Description: {todo.description}")
        print(f"\nTotal todos: {len(todos)}")

    def update_todo(self):
        """
        Handle updating an existing todo.
        """
        print("\n--- Update Todo ---")
        id_input = input("Enter the ID of the todo to update: ").strip()

        if not validate_todo_id(id_input):
            print("Error: Invalid ID. Please enter a positive integer.")
            return

        todo_id = convert_to_int(id_input)
        if not self.service.validate_todo_id(todo_id):
            print(f"Error: Todo with ID {todo_id} not found.")
            return

        todo = self.service.get_todo(todo_id)
        print(f"Current title: {todo.title}")
        if todo.description:
            print(f"Current description: {todo.description}")

        new_title = input("Enter new title (or press Enter to keep current): ").strip()
        new_description = input("Enter new description (or press Enter to keep current): ").strip()

        # Use None if user doesn't want to update a field
        title_to_update = new_title if new_title else None
        description_to_update = new_description if new_description else None

        # If user enters empty string for title, validate it
        if title_to_update is not None and not validate_todo_title(title_to_update):
            print("Error: Title cannot be empty.")
            return

        try:
            success = self.service.update_todo(todo_id, title_to_update, description_to_update)
            if success:
                print("Todo updated successfully.")
            else:
                print("Error: Failed to update todo.")
        except ValueError as e:
            print(f"Error: {e}")

    def delete_todo(self):
        """
        Handle deleting a todo.
        """
        print("\n--- Delete Todo ---")
        id_input = input("Enter the ID of the todo to delete: ").strip()

        if not validate_todo_id(id_input):
            print("Error: Invalid ID. Please enter a positive integer.")
            return

        todo_id = convert_to_int(id_input)
        if not self.service.validate_todo_id(todo_id):
            print(f"Error: Todo with ID {todo_id} not found.")
            return

        confirm = input(f"Are you sure you want to delete todo {todo_id}? (y/N): ").strip().lower()
        if confirm in ['y', 'yes']:
            success = self.service.delete_todo(todo_id)
            if success:
                print("Todo deleted successfully.")
            else:
                print("Error: Failed to delete todo.")
        else:
            print("Deletion cancelled.")

    def mark_todo_status(self):
        """
        Handle marking a todo as complete or incomplete.
        """
        print("\n--- Mark Todo Status ---")
        id_input = input("Enter the ID of the todo: ").strip()

        if not validate_todo_id(id_input):
            print("Error: Invalid ID. Please enter a positive integer.")
            return

        todo_id = convert_to_int(id_input)
        if not self.service.validate_todo_id(todo_id):
            print(f"Error: Todo with ID {todo_id} not found.")
            return

        todo = self.service.get_todo(todo_id)
        current_status = "complete" if todo.completed else "incomplete"
        new_status = "incomplete" if todo.completed else "complete"

        print(f"Todo '{todo.title}' is currently {current_status}.")
        confirm = input(f"Do you want to mark it as {new_status}? (y/N): ").strip().lower()

        if confirm in ['y', 'yes']:
            if new_status == "complete":
                success = self.service.mark_complete(todo_id)
            else:
                success = self.service.mark_incomplete(todo_id)

            if success:
                print(f"Todo marked as {new_status} successfully.")
            else:
                print("Error: Failed to update todo status.")
        else:
            print("Status change cancelled.")

    def run(self):
        """
        Run the main application loop.
        """
        print("Welcome to the Todo Console Application!")

        while True:
            self.display_menu()
            choice = self.get_user_choice()

            if choice == 1:
                self.add_todo()
            elif choice == 2:
                self.view_todos()
            elif choice == 3:
                self.update_todo()
            elif choice == 4:
                self.delete_todo()
            elif choice == 5:
                self.mark_todo_status()
            elif choice == 6:
                print("\nThank you for using the Todo Console Application!")
                break

            # Pause to let user see the result before showing the menu again
            input("\nPress Enter to continue...")

def main():
    """
    Main entry point for the application.
    """
    cli = TodoCLI()
    cli.run()

if __name__ == "__main__":
    main()