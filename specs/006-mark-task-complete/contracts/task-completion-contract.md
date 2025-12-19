# CLI Command Contracts for Task Completion

## Toggle Command Operation

### Operation: Toggle Task Completion Status
**Command Pattern:** `python main.py complete <task_id>` or `python main.py toggle <task_id>`

#### Request
- **Command Format:** `python main.py {command} {task_id}`
- **Parameters:**
  - `{command}`: Either "complete" or "toggle" (case-sensitive)
  - `{task_id}`: Integer representing the unique ID of the task to toggle (positive integer)

#### Successful Response
- **Exit Code:** 0
- **Output:** `"Task {id} marked as {status}"` where status is "completed" or "pending"
- **Example:** `"Task 1 marked as completed"`

#### Error Responses
1. **Invalid Task ID Format:**
   - **Exit Code:** 1
   - **Output:** `"Error: Task ID must be a number"`
   
2. **Task Not Found:**
   - **Exit Code:** 1
   - **Output:** `"Error: Task with ID {id} does not exist"`
   
3. **Missing Task ID:**
   - **Exit Code:** 1
   - **Output:** `"Error: Please provide a task ID to toggle"`

#### Behavior
- The command toggles the completion status of the specified task
- If the task was incomplete (False), it becomes complete (True)
- If the task was complete (True), it becomes incomplete (False)
- The command updates the in-memory task collection instantly
- The command provides immediate feedback about the new status

#### Examples
```
# Mark task 1 as complete (or toggle its status)
$ python main.py complete 1
Task 1 marked as completed

# Toggle task 2 back to pending
$ python main.py toggle 2
Task 2 marked as pending

# Attempt to toggle non-existent task
$ python main.py complete 99
Error: Task with ID 99 does not exist

# Attempt to use invalid ID format
$ python main.py complete abc
Error: Task ID must be a number
```

## Internal Service Contract

### Function: toggle_task_status(task_id: int)
- **Input:** task_id (integer) - The ID of the task to toggle
- **Output:** Dictionary with keys:
  - `success` (bool): True if toggle was successful, False otherwise
  - `message` (str): Human-readable message about the result
  - `new_status` (str): "completed" or "pending" if successful
- **Side Effects:** Modifies the in-memory task collection

**Success Response Example:**
```python
{
    "success": True,
    "message": "Task 1 marked as completed",
    "new_status": "completed"
}
```

**Error Response Example:**
```python
{
    "success": False,
    "message": "Error: Task with ID 99 does not exist",
    "new_status": None
}
```