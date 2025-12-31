"""
Input validation utilities for the todo console application.

This module provides functions to validate user inputs
to ensure they meet the required criteria.
"""

from typing import Union


def validate_todo_title(title: str) -> bool:
    """
    Validate that a todo title is not empty.

    Args:
        title (str): The title to validate

    Returns:
        bool: True if valid, False otherwise
    """
    if not title or not title.strip():
        return False
    return True


def validate_todo_id(todo_id: str) -> bool:
    """
    Validate that a todo ID is a positive integer.

    Args:
        todo_id (str): The ID to validate

    Returns:
        bool: True if valid, False otherwise
    """
    try:
        id_int = int(todo_id)
        return id_int > 0
    except ValueError:
        return False


def convert_to_int(value: str) -> Union[int, None]:
    """
    Convert a string to an integer.

    Args:
        value (str): The string to convert

    Returns:
        int: The converted integer, or None if conversion fails
    """
    try:
        return int(value)
    except ValueError:
        return None


def is_valid_menu_choice(choice: str, min_choice: int, max_choice: int) -> bool:
    """
    Validate that a menu choice is within the valid range.

    Args:
        choice (str): The menu choice to validate
        min_choice (int): Minimum valid choice
        max_choice (int): Maximum valid choice

    Returns:
        bool: True if valid, False otherwise
    """
    try:
        choice_int = int(choice)
        return min_choice <= choice_int <= max_choice
    except ValueError:
        return False