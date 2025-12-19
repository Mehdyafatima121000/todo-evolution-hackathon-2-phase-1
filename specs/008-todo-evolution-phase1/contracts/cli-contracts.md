# CLI Command Contracts: Todo Evolution Phase I

## Contract: Add Task Command

**Command Pattern**:
```
python src/main.py add "<task description>"
```

**Parameters**:
- `action`: Fixed value "add"
- `task_description`: String representing the content of the new task (required)

**Success Response**:
- Return code: 0
- Output: "Task added successfully with ID: X" where X is the assigned task ID

**Error Responses**:
- Return code: 1
- Output: "Error: Task description cannot be empty" (if description is empty or contains only whitespace)

**Validations**:
- Task description must not be empty or contain only whitespace

---

## Contract: List Tasks Command

**Command Pattern**:
```
python src/main.py list
```

**Parameters**:
- `action`: Fixed value "list"

**Success Response**:
- Return code: 0
- Output: Formatted table or list of all tasks showing ID, title, and completion status
- For empty list: "No tasks found."

**Error Responses**:
- No error conditions defined; should always succeed

---

## Contract: Update Task Command

**Command Pattern**:
```
python src/main.py update <task_id> "<new_task_description>"
```

**Parameters**:
- `action`: Fixed value "update"
- `task_id`: Integer representing the ID of the task to update (required)
- `new_task_description`: String representing the updated content of the task (required)

**Success Response**:
- Return code: 0
- Output: "Task X updated successfully" where X is the task ID

**Error Responses**:
- Return code: 1
- Output: "Error: Task with ID X not found" (if task doesn't exist)
- Output: "Error: Invalid task ID format" (if ID is not a valid integer)

**Validations**:
- Task ID must exist in the system
- New task description must not be empty or contain only whitespace

---

## Contract: Delete Task Command

**Command Pattern**:
```
python src/main.py delete <task_id>
```

**Parameters**:
- `action`: Fixed value "delete" 
- `task_id`: Integer representing the ID of the task to delete (required)

**Success Response**:
- Return code: 0
- Output: "Task X deleted successfully" where X is the task ID

**Error Responses**:
- Return code: 1
- Output: "Error: Task with ID X not found" (if task doesn't exist)
- Output: "Error: Invalid task ID format" (if ID is not a valid integer)

**Validations**:
- Task ID must exist in the system

---

## Contract: Complete Task Command

**Command Pattern**:
```
python src/main.py complete <task_id>
```

**Parameters**:
- `action`: Fixed value "complete"
- `task_id`: Integer representing the ID of the task to mark as complete (required)

**Success Response**:
- Return code: 0
- Output: "Task X marked as complete" where X is the task ID

**Error Responses**:
- Return code: 1
- Output: "Error: Task with ID X not found" (if task doesn't exist)
- Output: "Error: Invalid task ID format" (if ID is not a valid integer)

**Validations**:
- Task ID must exist in the system