"""
Todo data model for the console application.

This module defines the Todo class that represents a single task
with an ID, title, description, and completion status.
"""

from typing import Optional


class Todo:
    """
    Represents a single todo item with id, title, description, and completion status.
    """

    def __init__(self, id: int, title: str, description: str = "", completed: bool = False):
        """
        Initialize a Todo object.

        Args:
            id (int): Unique identifier for the todo
            title (str): Title of the todo
            description (str): Optional description of the todo
            completed (bool): Completion status (default: False)
        """
        if not title or not title.strip():
            raise ValueError("Title cannot be empty")

        self.id = id
        self.title = title.strip()
        self.description = description.strip()
        self.completed = completed

    def __str__(self) -> str:
        """
        String representation of the todo item.

        Returns:
            str: Formatted string with todo details
        """
        status = "X" if self.completed else "O"
        return f"[{status}] {self.id}. {self.title}"

    def __repr__(self) -> str:
        """
        Detailed string representation of the todo item.

        Returns:
            str: Detailed representation of the todo
        """
        return f"Todo(id={self.id}, title='{self.title}', description='{self.description}', completed={self.completed})"


class TodoList:
    """
    Represents a collection of Todo items stored in memory.
    """

    def __init__(self):
        """
        Initialize an empty todo list with auto-incrementing ID counter.
        """
        self.todos = []
        self.next_id = 1

    def add_todo(self, title: str, description: str = "") -> Todo:
        """
        Add a new todo to the list.

        Args:
            title (str): Title of the new todo
            description (str): Optional description of the new todo

        Returns:
            Todo: The newly created Todo object
        """
        todo = Todo(self.next_id, title, description)
        self.todos.append(todo)
        self.next_id += 1
        return todo

    def get_todo(self, todo_id: int) -> Optional[Todo]:
        """
        Get a todo by its ID.

        Args:
            todo_id (int): ID of the todo to retrieve

        Returns:
            Todo: The todo object if found, None otherwise
        """
        for todo in self.todos:
            if todo.id == todo_id:
                return todo
        return None

    def update_todo(self, todo_id: int, title: str = None, description: str = None) -> bool:
        """
        Update an existing todo's title and/or description.

        Args:
            todo_id (int): ID of the todo to update
            title (str, optional): New title for the todo
            description (str, optional): New description for the todo

        Returns:
            bool: True if update was successful, False if todo not found
        """
        todo = self.get_todo(todo_id)
        if not todo:
            return False

        if title is not None:
            if not title or not title.strip():
                raise ValueError("Title cannot be empty")
            todo.title = title.strip()

        if description is not None:
            todo.description = description.strip()

        return True

    def delete_todo(self, todo_id: int) -> bool:
        """
        Delete a todo by its ID.

        Args:
            todo_id (int): ID of the todo to delete

        Returns:
            bool: True if deletion was successful, False if todo not found
        """
        todo = self.get_todo(todo_id)
        if not todo:
            return False

        self.todos.remove(todo)
        return True

    def mark_complete(self, todo_id: int) -> bool:
        """
        Mark a todo as complete.

        Args:
            todo_id (int): ID of the todo to mark as complete

        Returns:
            bool: True if marking was successful, False if todo not found
        """
        todo = self.get_todo(todo_id)
        if not todo:
            return False

        todo.completed = True
        return True

    def mark_incomplete(self, todo_id: int) -> bool:
        """
        Mark a todo as incomplete.

        Args:
            todo_id (int): ID of the todo to mark as incomplete

        Returns:
            bool: True if marking was successful, False if todo not found
        """
        todo = self.get_todo(todo_id)
        if not todo:
            return False

        todo.completed = False
        return True

    def get_all_todos(self) -> list:
        """
        Get all todos in the list.

        Returns:
            list: List of all Todo objects
        """
        return self.todos.copy()

    def get_next_id(self) -> int:
        """
        Get the next available ID for a new todo.

        Returns:
            int: The next available ID
        """
        return self.next_id