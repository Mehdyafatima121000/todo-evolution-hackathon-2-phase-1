# Data Model: Todo Evolution Phase I

## Entity: TodoItem

**Description**: Represents a single todo task with properties as defined in the feature specification.

**Attributes**:
- `id` (int): Unique sequential numeric identifier assigned when the task is created, used for referencing in CLI commands
- `title` (str): The main description/content of the task, equivalent to the "task description" in user stories
- `description` (str, optional): Additional details about the task (nullable)
- `completed` (bool): Boolean flag indicating whether the task has been completed, defaults to False
- `created_timestamp` (datetime): Timestamp when the task was created, for tracking purposes

**Validation Rules**:
- `id` must be unique within the system
- `title` cannot be empty or contain only whitespace (minimum length: 1 character after trimming)
- `completed` is a boolean value only (True/False)
- `created_timestamp` is set automatically when the item is instantiated

**Example**:
```python
from datetime import datetime

class TodoItem:
    def __init__(self, id: int, title: str, description: str = None):
        if not title or not title.strip():
            raise ValueError("Title cannot be empty or contain only whitespace")
        
        self.id = id
        self.title = title.strip()
        self.description = description
        self.completed = False
        self.created_timestamp = datetime.now()
```

## Entity: TodoList

**Description**: A collection of TodoItem objects stored in-memory, providing methods for CRUD operations as required by the user stories.

**Attributes**:
- `tasks` (list[TodoItem]): Internal storage of TodoItem instances

**Methods**:
- `add_task(title: str, description: str = None) -> TodoItem`: Creates and adds a new TodoItem to the list
- `get_all_tasks() -> list[TodoItem]`: Returns all tasks in the list
- `get_task_by_id(task_id: int) -> TodoItem`: Retrieves a specific task by its ID
- `update_task(task_id: int, new_title: str, new_description: str = None) -> bool`: Updates an existing task
- `delete_task(task_id: int) -> bool`: Removes a task from the list
- `mark_completed(task_id: int) -> bool`: Marks a specific task as completed

**Validation Rules**:
- Task IDs must exist when performing update/delete/complete operations
- Task titles must meet validation rules when updating

**State Transitions**:
- `created` → `completed`: When mark_completed() is called
- `completed` → `completed`: When mark_completed() is called on an already completed task (no change)