"""
Model representing a single todo task with properties as defined in the feature specification.
"""

from datetime import datetime
from typing import Optional


class TodoItem:
    """
    Represents a single todo task.

    Attributes:
        id (int): Unique sequential numeric identifier assigned when the task is created
        title (str): The main description/content of the task
        description (str, optional): Additional details about the task
        completed (bool): Boolean flag indicating whether the task has been completed
        created_timestamp (datetime): Timestamp when the task was created
    """

    def __init__(self, id: int, title: str, description: Optional[str] = None):
        """
        Initialize a new TodoItem.

        Args:
            id (int): Unique sequential numeric identifier
            title (str): The main description/content of the task
            description (str, optional): Additional details about the task

        Raises:
            ValueError: If title is empty or contains only whitespace
        """
        if not title or not title.strip():
            raise ValueError("Title cannot be empty or contain only whitespace")

        self.id = id
        self.title = title.strip()
        self.description = description
        self.completed = False
        self.created_timestamp = datetime.now()

    def __str__(self) -> str:
        """String representation of the TodoItem."""
        status = "X" if self.completed else "O"
        return f"[{status}] {self.id}: {self.title}"

    def __repr__(self) -> str:
        """Developer-friendly representation of the TodoItem."""
        return f"TodoItem(id={self.id}, title='{self.title}', completed={self.completed})"

    def mark_completed(self) -> None:
        """Mark the task as completed."""
        self.completed = True

    def update_title(self, new_title: str) -> None:
        """
        Update the task title.

        Args:
            new_title (str): The new title for the task

        Raises:
            ValueError: If new_title is empty or contains only whitespace
        """
        if not new_title or not new_title.strip():
            raise ValueError("Title cannot be empty or contain only whitespace")

        self.title = new_title.strip()

    def update_description(self, new_description: Optional[str]) -> None:
        """
        Update the task description.

        Args:
            new_description (str, optional): The new description for the task
        """
        self.description = new_description