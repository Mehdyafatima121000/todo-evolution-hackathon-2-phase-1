# Quickstart Guide: Mark Task Complete Feature

## Overview
This guide explains how to use the task completion toggling functionality in the todo-evolution CLI application.

## Prerequisites
- Python 3.13 or higher installed
- Clone the repository: `git clone <repository-url>`
- Navigate to the project directory: `cd todo-evolution`

## Basic Usage

### Toggle Task Completion Status
To toggle the completion status of a task using its ID:

```bash
python main.py complete <task_id>
```

Or alternatively:

```bash
python main.py toggle <task_id>
```

**Examples:**
```bash
# Mark task 1 as complete (or toggle its status if already complete)
python main.py complete 1

# Toggle task 2 back to pending
python main.py toggle 2
```

## Expected Behavior
- If the task was incomplete, it will be marked as complete
- If the task was complete, it will be marked as pending (incomplete)
- You will see a confirmation message showing the new status
- The task list will reflect the updated status immediately

## Error Handling
- If you provide an invalid task ID (non-numeric), you'll see: `"Error: Task ID must be a number"`
- If you provide an ID that doesn't exist, you'll see: `"Error: Task with ID {id} does not exist"`
- If you don't provide an ID, you'll see: `"Error: Please provide a task ID to toggle"`

## Integration Notes
This feature is designed to work with an existing task list. If you need to add tasks first, use the appropriate add command before trying to toggle completion status.