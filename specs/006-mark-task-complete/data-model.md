# Data Model for Mark Task Complete Feature

## Entities

### TodoTask
Represents a single todo task with the ability to track its completion status.

**Fields:**
- `id` (int): Unique identifier for the task, sequentially assigned starting from 1
- `title` (str): Brief title/description of the task
- `description` (str): Detailed description of the task (optional, can be empty)
- `completed` (bool): Flag indicating whether the task is completed (True) or pending (False)

**Example:**
```python
{
    "id": 1,
    "title": "Buy groceries",
    "description": "Milk, bread, eggs, fruits",
    "completed": False
}
```

## Collections

### TaskCollection
An in-memory collection of TodoTask entities stored as a dictionary where the key is the task ID and the value is the TodoTask object.

**Structure:**
```python
{
    1: {
        "id": 1,
        "title": "Buy groceries",
        "description": "Milk, bread, eggs, fruits",
        "completed": False
    },
    2: {
        "id": 2,
        "title": "Walk the dog",
        "description": "",
        "completed": True
    }
}
```

## Operations

### ToggleOperation
Represents the action of toggling a TodoTask's completion status.

**Parameters:**
- `task_id` (int): The ID of the task to be toggled

**Behavior:**
1. If task exists and `completed` is `False`, set `completed` to `True`
2. If task exists and `completed` is `True`, set `completed` to `False`
3. If task does not exist, return appropriate error response
4. Returns confirmation message with the new status

### Validation Rules
- `id` must be a positive integer
- `title` must be a non-empty string
- `completed` must be a boolean value
- `description` may be an empty string