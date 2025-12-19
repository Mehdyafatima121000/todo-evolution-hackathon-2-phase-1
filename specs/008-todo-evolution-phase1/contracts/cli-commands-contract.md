# CLI Command Contracts for Todo Evolution Phase I

## Add Command Operation

### Operation: Add New Todo Task
**Command Pattern:** `python src/main.py add "<task title>"` or `python src/main.py add "<task title>" "<task description>"`

#### Request
- **Command Format:** `python src/main.py add {title} [{description}]`
- **Parameters:**
  - `{title}`: String representing the title/description of the task to add (required)
  - `{description}`: Optional string with additional details about the task

#### Successful Response
- **Exit Code:** 0
- **Output:** `"Task {id} added: {title}"`
- **Example:** `"Task 1 added: Buy groceries"`

#### Error Responses
1. **Empty Title:**
   - **Exit Code:** 1
   - **Output:** `"Error: Task title cannot be empty"`

#### Behavior
- The command creates a new task with a unique, sequential ID
- The task is added to the in-memory task collection
- The command provides immediate feedback with the new task ID

#### Examples
```
# Add a task with title only
$ python src/main.py add "Buy groceries"
Task 1 added: Buy groceries

# Add a task with title and description
$ python src/main.py add "Buy groceries" "Milk, bread, eggs"
Task 2 added: Buy groceries

# Attempt to add empty task
$ python src/main.py add ""
Error: Task title cannot be empty
```

## List Command Operation

### Operation: List All Todo Tasks
**Command Pattern:** `python src/main.py list`

#### Request
- **Command Format:** `python src/main.py list`
- **Parameters:** None

#### Successful Response
- **Exit Code:** 0
- **Output:** Formatted list of all tasks showing ID, status (completed/pending), title, and description
- **Example:**
  ```
  ID  Status  Title
  --  ------  -----
  1   O       Buy groceries
  2   X       Complete report
  ```

#### Error Responses
- No error responses defined (command succeeds even with empty list)

#### Behavior
- The command displays all tasks in the in-memory collection
- Completed tasks are marked with 'X', pending tasks with 'O'
- If no tasks exist, the command displays "No tasks available."

#### Examples
```
# List all tasks
$ python src/main.py list
ID  Status  Title
--  ------  -----
1   O       Buy groceries
2   X       Complete report

# List with no tasks
$ python src/main.py list
No tasks available.
```

## Update Command Operation

### Operation: Update Todo Task
**Command Pattern:** `python src/main.py update <task_id> "<new_title>"` or `python src/main.py update <task_id> "<new_title>" "<new_description>"`

#### Request
- **Command Format:** `python src/main.py update {task_id} {new_title} [{new_description}]`
- **Parameters:**
  - `{task_id}`: Integer representing the unique ID of the task to update
  - `{new_title}`: String with the new title for the task
  - `{new_description}`: Optional string with the new description for the task

#### Successful Response
- **Exit Code:** 0
- **Output:** `"Task {id} updated: {new_title}"`
- **Example:** `"Task 1 updated: Updated task name"`

#### Error Responses
1. **Invalid Task ID Format:**
   - **Exit Code:** 1
   - **Output:** `"Error: Task ID must be a number"`

2. **Task Not Found:**
   - **Exit Code:** 1
   - **Output:** `"Error: Task with ID {id} does not exist"`

3. **Empty Title:**
   - **Exit Code:** 1
   - **Output:** `"Error: Task title cannot be empty"`

#### Behavior
- The command updates the title and description of the specified task
- The command preserves the task ID and completion status
- The command provides immediate feedback about the update

#### Examples
```
# Update a task title
$ python src/main.py update 1 "Updated task title"
Task 1 updated: Updated task title

# Update a task title and description
$ python src/main.py update 1 "Updated title" "Updated description"
Task 1 updated: Updated title

# Attempt to update non-existent task
$ python src/main.py update 99 "New title"
Error: Task with ID 99 does not exist

# Attempt to update with invalid ID
$ python src/main.py update abc "New title"
Error: Task ID must be a number
```

## Delete Command Operation

### Operation: Delete Todo Task
**Command Pattern:** `python src/main.py delete <task_id>`

#### Request
- **Command Format:** `python src/main.py delete {task_id}`
- **Parameters:**
  - `{task_id}`: Integer representing the unique ID of the task to delete

#### Successful Response
- **Exit Code:** 0
- **Output:** `"Task {id} deleted"`
- **Example:** `"Task 1 deleted"`

#### Error Responses
1. **Invalid Task ID Format:**
   - **Exit Code:** 1
   - **Output:** `"Error: Task ID must be a number"`

2. **Task Not Found:**
   - **Exit Code:** 1
   - **Output:** `"Error: Task with ID {id} does not exist"`

#### Behavior
- The command removes the specified task from the in-memory collection
- The command provides immediate feedback about the deletion

#### Examples
```
# Delete a task
$ python src/main.py delete 1
Task 1 deleted

# Attempt to delete non-existent task
$ python src/main.py delete 99
Error: Task with ID 99 does not exist

# Attempt to delete with invalid ID
$ python src/main.py delete abc
Error: Task ID must be a number
```

## Complete Command Operation

### Operation: Mark Task as Complete
**Command Pattern:** `python src/main.py complete <task_id>`

#### Request
- **Command Format:** `python src/main.py complete {task_id}`
- **Parameters:**
  - `{task_id}`: Integer representing the unique ID of the task to mark as complete

#### Successful Response
- **Exit Code:** 0
- **Output:** `"Task {id} marked as completed"`
- **Example:** `"Task 1 marked as completed"`

#### Error Responses
1. **Invalid Task ID Format:**
   - **Exit Code:** 1
   - **Output:** `"Error: Task ID must be a number"`

2. **Task Not Found:**
   - **Exit Code:** 1
   - **Output:** `"Error: Task with ID {id} does not exist"`

#### Behavior
- The command marks the specified task as completed (True)
- The command provides immediate feedback about the status change

#### Examples
```
# Mark task as complete
$ python src/main.py complete 1
Task 1 marked as completed

# Attempt to complete non-existent task
$ python src/main.py complete 99
Error: Task with ID 99 does not exist

# Attempt to complete with invalid ID
$ python src/main.py complete abc
Error: Task ID must be a number
```