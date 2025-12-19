# Quickstart Guide: Todo Evolution Phase I

## Setup

1. Clone the repository
2. Ensure you have Python 3.13+ installed
3. Install dependencies (if any are added in future phases):

```bash
pip install -r requirements.txt
```

## Running the Application

The main entry point is at `src/main.py` as required by FR-001. All commands should be run from the project root:

```bash
# Add a new task
python src/main.py add "Buy groceries"

# List all tasks
python src/main.py list

# Update a task (ID 1 in this example)
python src/main.py update 1 "Buy groceries - milk and bread"

# Mark a task as complete (ID 1 in this example)
python src/main.py complete 1

# Delete a task (ID 1 in this example)
python src/main.py delete 1
```

## Project Structure

```
src/
├── main.py               # Entry point for the CLI application
├── models/
│   └── todo_item.py      # Defines the TodoItem class and related models
├── services/
│   └── todo_service.py   # Business logic for managing todo items
└── cli/
    └── main.py           # Legacy entry point (redirects to src/main.py)

tests/
├── unit/
│   ├── test_models/      # Unit tests for model classes
│   └── test_services/    # Unit tests for service functions
└── integration/
    └── test_cli/         # Integration tests for CLI commands
```

## Developing

1. Make changes to the appropriate module (models, services, or cli)
2. Write tests for your changes following the TDD approach
3. Run tests to verify functionality:
```bash
pytest
```

## Testing

Run all tests with pytest:
```bash
pytest
```

Run specific test modules:
```bash
# Run only unit tests
pytest tests/unit/

# Run only integration tests  
pytest tests/integration/

# Run with coverage
pytest --cov=src
```

## Common Issues

- **Command not found**: Ensure you're running commands from the project root directory
- **Invalid task ID**: Task IDs must be integers that correspond to existing tasks
- **Empty task description**: Descriptions cannot be empty or consist only of whitespace