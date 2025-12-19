import sys
import os
# Add the project root to the path so we can import main
sys.path.insert(0, os.path.abspath('.'))

import main


def test_toggle_functionality():
    """Test the toggle functionality without initial task creation"""
    # Reset the global state for consistent testing
    main.tasks = {}
    main.next_task_id = 1
    
    # Add a single test task
    main.add_task("Test task", "Description for test task")
    
    print("Initial state:")
    print(f"Task 1 completed: {main.tasks[1]['completed']}")
    
    # Toggle the task
    result1 = main.toggle_task_status(1)
    print(f"First toggle result: {result1['message']}")
    print(f"Task 1 completed: {main.tasks[1]['completed']}")
    
    # Toggle the task again
    result2 = main.toggle_task_status(1)
    print(f"Second toggle result: {result2['message']}")
    print(f"Task 1 completed: {main.tasks[1]['completed']}")
    
    # Toggle the task a third time
    result3 = main.toggle_task_status(1)
    print(f"Third toggle result: {result3['message']}")
    print(f"Task 1 completed: {main.tasks[1]['completed']}")


if __name__ == "__main__":
    test_toggle_functionality()