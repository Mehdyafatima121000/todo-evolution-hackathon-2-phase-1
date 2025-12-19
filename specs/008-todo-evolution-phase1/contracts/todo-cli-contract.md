# API Contract: Todo CLI Operations

## Overview
This document defines the API contract for the Todo CLI application, specifying the commands, their parameters, expected inputs, and outputs.

## Common Response Format
All CLI operations follow the same output format:
- Success: Plain text describing the outcome
- Error: Error message prefixed with "Error: "

## Operations

### 1. Add Todo
**Command**: `python src/main.py add "<task_description>"`

**Parameters**:
- `<task_description>` (string, required): The text describing the task to add

**Success Response**:
```
Task "task_description" added with ID: <id>
```

**Error Responses**:
```
Error: Task description cannot be empty
```

**Example**:
```
$ python src/main.py add "Buy groceries"
Task "Buy groceries" added with ID: 1
```

### 2. List Todos
**Command**: `python src/main.py list`

**Parameters**: None

**Success Response**:
```
ID  Status     Created At              Task
--  --------   -------------------     --------------------
1   Pending    2025-12-18 10:30:00     Buy groceries
2   Completed  2025-12-18 09:15:00     Send emails
3   Pending    2025-12-18 08:45:00     Write report

Total: 3 tasks
```

**Empty List Response**:
```
No tasks in your todo list.
```

**Example**:
```
$ python src/main.py list
ID  Status     Created At              Task
--  --------   -------------------     --------------------
1   Pending    2025-12-18 10:30:00     Buy groceries

Total: 1 task
```

### 3. Update Todo
**Command**: `python src/main.py update <task_id> "<new_task_description>"`

**Parameters**:
- `<task_id>` (integer, required): The ID of the task to update
- `<new_task_description>` (string, required): The new text for the task

**Success Response**:
```
Task ID <id> updated successfully
```

**Error Responses**:
```
Error: Invalid task ID format
```
```
Error: Task with ID <id> does not exist
```
```
Error: Task description cannot be empty
```

**Example**:
```
$ python src/main.py update 1 "Buy groceries - organic only"
Task ID 1 updated successfully
```

### 4. Delete Todo
**Command**: `python src/main.py delete <task_id>`

**Parameters**:
- `<task_id>` (integer, required): The ID of the task to delete

**Success Response**:
```
Task ID <id> deleted successfully
```

**Error Responses**:
```
Error: Invalid task ID format
```
```
Error: Task with ID <id> does not exist
```

**Example**:
```
$ python src/main.py delete 1
Task ID 1 deleted successfully
```

### 5. Mark Todo Complete
**Command**: `python src/main.py complete <task_id>`

**Parameters**:
- `<task_id>` (integer, required): The ID of the task to mark as complete

**Success Response**:
```
Task ID <id> marked as complete
```

**Error Responses**:
```
Error: Invalid task ID format
```
```
Error: Task with ID <id> does not exist
```
```
Error: Task is already completed
```

**Example**:
```
$ python src/main.py complete 1
Task ID 1 marked as complete
```

## Error Codes Mapping
While the CLI doesn't return numerical error codes, the error messages map to the following conceptual codes:
- `TODO_INVALID_INPUT` (400 equivalent): Input validation failed
- `TODO_NOT_FOUND` (404 equivalent): Requested task doesn't exist
- `TODO_STATE_ERROR` (409 equivalent): Operation conflicts with current state (e.g., already completed)