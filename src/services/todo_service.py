"""
Service layer for managing todo items with in-memory storage.
Implements the business logic for CRUD operations on todo items.
"""

from typing import List, Optional
from src.models.todo_item import TodoItem


class TodoService:
    """
    Service class for managing TodoItem objects in-memory.
    
    Provides methods for adding, retrieving, updating, deleting, 
    and marking tasks as completed.
    """
    
    def __init__(self):
        """Initialize the service with an empty list of tasks."""
        self._tasks: List[TodoItem] = []
        self._next_id = 1

    def add_task(self, title: str, description: Optional[str] = None) -> TodoItem:
        """
        Creates and adds a new TodoItem to the list.
        
        Args:
            title (str): The title of the new task
            description (str, optional): The description of the new task
            
        Returns:
            TodoItem: The newly created task with assigned ID
        """
        task = TodoItem(id=self._next_id, title=title, description=description)
        self._tasks.append(task)
        self._next_id += 1
        return task

    def get_all_tasks(self) -> List[TodoItem]:
        """
        Returns all tasks in the list.
        
        Returns:
            List[TodoItem]: All tasks in the service
        """
        return self._tasks.copy()

    def get_task_by_id(self, task_id: int) -> Optional[TodoItem]:
        """
        Retrieves a specific task by its ID.
        
        Args:
            task_id (int): The ID of the task to retrieve
            
        Returns:
            TodoItem: The task with the specified ID or None if not found
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def update_task(self, task_id: int, new_title: str, new_description: Optional[str] = None) -> bool:
        """
        Updates an existing task.
        
        Args:
            task_id (int): ID of the task to update
            new_title (str): New title for the task
            new_description (str, optional): New description for the task
            
        Returns:
            bool: True if the task was found and updated, False otherwise
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return False
        
        try:
            task.update_title(new_title)
            task.update_description(new_description)
            return True
        except ValueError:
            # Title validation failed
            return False

    def delete_task(self, task_id: int) -> bool:
        """
        Removes a task from the list.
        
        Args:
            task_id (int): ID of the task to delete
            
        Returns:
            bool: True if the task was found and deleted, False otherwise
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return False
        
        self._tasks.remove(task)
        return True

    def mark_completed(self, task_id: int) -> bool:
        """
        Marks a specific task as completed.
        
        Args:
            task_id (int): ID of the task to mark as completed
            
        Returns:
            bool: True if the task was found and marked as completed, False otherwise
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return False
        
        task.mark_completed()
        return True

    def get_next_id(self) -> int:
        """
        Gets the next available ID without assigning it.
        
        Returns:
            int: The next ID that would be assigned to a new task
        """
        return self._next_id