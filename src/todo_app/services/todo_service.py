"""
Todo service for the console application.

This module contains the business logic for managing todos,
including validation and error handling.
"""

from typing import Optional
from todo_app.models.todo import Todo, TodoList


class TodoService:
    """
    Service class that handles business logic for todo operations.
    """

    def __init__(self):
        """
        Initialize the todo service with an empty todo list.
        """
        self.todo_list = TodoList()

    def add_todo(self, title: str, description: str = "") -> Todo:
        """
        Add a new todo with validation.

        Args:
            title (str): Title of the new todo
            description (str): Optional description of the new todo

        Returns:
            Todo: The newly created Todo object

        Raises:
            ValueError: If title is empty or None
        """
        if not title or not title.strip():
            raise ValueError("Todo title cannot be empty")

        return self.todo_list.add_todo(title, description)

    def view_todos(self) -> list:
        """
        Get all todos in the list.

        Returns:
            list: List of all Todo objects
        """
        return self.todo_list.get_all_todos()

    def update_todo(self, todo_id: int, title: str = None, description: str = None) -> bool:
        """
        Update an existing todo with validation.

        Args:
            todo_id (int): ID of the todo to update
            title (str, optional): New title for the todo
            description (str, optional): New description for the todo

        Returns:
            bool: True if update was successful, False if todo not found

        Raises:
            ValueError: If new title is empty
        """
        return self.todo_list.update_todo(todo_id, title, description)

    def delete_todo(self, todo_id: int) -> bool:
        """
        Delete a todo by ID.

        Args:
            todo_id (int): ID of the todo to delete

        Returns:
            bool: True if deletion was successful, False if todo not found
        """
        return self.todo_list.delete_todo(todo_id)

    def mark_complete(self, todo_id: int) -> bool:
        """
        Mark a todo as complete.

        Args:
            todo_id (int): ID of the todo to mark as complete

        Returns:
            bool: True if marking was successful, False if todo not found
        """
        return self.todo_list.mark_complete(todo_id)

    def mark_incomplete(self, todo_id: int) -> bool:
        """
        Mark a todo as incomplete.

        Args:
            todo_id (int): ID of the todo to mark as incomplete

        Returns:
            bool: True if marking was successful, False if todo not found
        """
        return self.todo_list.mark_incomplete(todo_id)

    def get_todo(self, todo_id: int) -> Optional[Todo]:
        """
        Get a specific todo by ID.

        Args:
            todo_id (int): ID of the todo to retrieve

        Returns:
            Todo: The todo object if found, None otherwise
        """
        return self.todo_list.get_todo(todo_id)

    def validate_todo_id(self, todo_id: int) -> bool:
        """
        Check if a todo with the given ID exists.

        Args:
            todo_id (int): ID to validate

        Returns:
            bool: True if todo exists, False otherwise
        """
        return self.todo_list.get_todo(todo_id) is not None