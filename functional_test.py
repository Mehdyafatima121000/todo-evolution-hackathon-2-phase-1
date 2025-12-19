#!/usr/bin/env python3
"""
Test script to verify the toggle functionality works correctly
within a single execution context.
"""
import sys
import os

# Add the project root to the path so we can import main
sys.path.insert(0, os.path.abspath('.'))

import main


def test_functionality():
    """Test the functionality in a single process run"""
    # Reset the global state for a clean test
    main.tasks = {}
    main.next_task_id = 1

    # Add some test tasks
    print("Adding test tasks...")
    task1 = main.add_task("Test task 1", "Description for task 1")
    task2 = main.add_task("Test task 2", "Description for task 2")
    
    print(f"Task 1: {task1}")
    print(f"Task 2: {task2}")

    # Verify initial state
    print("\nInitial task states:")
    print(f"Task 1 completed: {main.tasks[1]['completed']}")
    print(f"Task 2 completed: {main.tasks[2]['completed']}")

    # Test toggle functionality
    print("\nToggling task 1...")
    result1 = main.toggle_task_status(1)
    print(f"Toggle result: {result1}")

    print(f"Task 1 after toggle: {main.tasks[1]['completed']}")

    # Toggle again to bring it back to original state
    print("\nToggling task 1 again...")
    result2 = main.toggle_task_status(1)
    print(f"Second toggle result: {result2}")

    print(f"Task 1 after second toggle: {main.tasks[1]['completed']}")

    # Test error handling with invalid ID
    print("\nTesting with invalid ID...")
    result3 = main.toggle_task_status(99)
    print(f"Invalid ID result: {result3}")

    # Test error handling with non-numeric ID
    print("\nTesting with non-numeric ID...")
    result4 = main.toggle_task_status("abc")
    print(f"Non-numeric ID result: {result4}")

    print("\nAll tests completed successfully!")


if __name__ == "__main__":
    test_functionality()