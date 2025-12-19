#!/usr/bin/env python3
"""
Test script for the REPL-style CLI application.
This script tests the functionality of the interactive CLI without requiring user input.
"""

import sys
import os
import subprocess
import threading
import time

# Add the project root to the path
sys.path.insert(0, os.path.abspath('.'))

from src.services.todo_service import TodoService
from src.models.todo_item import TodoItem


def test_todo_service():
    """Test the TodoService functionality directly."""
    print("Testing TodoService functionality...")
    
    service = TodoService()
    
    # Test adding tasks
    task1 = service.add_task("Buy groceries", "Milk, bread, eggs")
    print(f"Added task: {task1}")
    
    task2 = service.add_task("Walk the dog")
    print(f"Added task: {task2}")
    
    # Test getting all tasks
    tasks = service.get_all_tasks()
    print(f"Total tasks: {len(tasks)}")
    
    # Test updating a task
    success = service.update_task(task1.id, "Buy groceries and cook dinner", "Milk, bread, eggs, chicken")
    print(f"Updated task {task1.id}: {success}")
    
    # Test marking as complete
    success = service.mark_completed(task1.id)
    print(f"Marked task {task1.id} as complete: {success}")
    
    # Test deleting a task
    success = service.delete_task(task2.id)
    print(f"Deleted task {task2.id}: {success}")
    
    # Final check
    tasks = service.get_all_tasks()
    print(f"Final total tasks: {len(tasks)}")
    for task in tasks:
        print(f"  {task}")


def test_todo_item_model():
    """Test the TodoItem model functionality."""
    print("\nTesting TodoItem model...")
    
    # Test creating a task
    task = TodoItem(1, "Test task", "Test description")
    print(f"Created task: {task}")
    print(f"Task repr: {repr(task)}")
    
    # Test marking as completed
    task.mark_completed()
    print(f"After marking as completed: {task}")
    
    # Test updating title
    task.update_title("Updated test task")
    print(f"After updating title: {task}")
    
    # Test updating description
    task.update_description("Updated test description")
    print(f"Task with updated description: {task}")


def simulate_cli_commands():
    """Simulates CLI commands by importing and calling the functions directly."""
    print("\nSimulating CLI command handling...")
    
    # Import the functions from main.py
    from src.main import handle_add, handle_view, handle_update, handle_delete, handle_complete
    from src.services.todo_service import TodoService
    
    service = TodoService()
    
    # Simulate 'add' command
    print("Simulating: add 'Complete project' 'Finish the todo app'")
    handle_add(service, ["Complete", "project", "Finish", "the", "todo", "app"])
    
    print("Simulating: add 'Review code'")
    handle_add(service, ["Review", "code"])
    
    # Simulate 'view' command
    print("\nSimulating: view")
    handle_view(service, [])
    
    # Simulate 'update' command
    print("\nSimulating: update 1 'Complete Todo Evolution Project'")
    handle_update(service, ["1", "Complete", "Todo", "Evolution", "Project"])
    
    # Simulate 'complete' command
    print("\nSimulating: complete 1")
    handle_complete(service, ["1"])
    
    # Simulate 'view' command again to see changes
    print("\nSimulating: view")
    handle_view(service, [])
    
    # Simulate 'delete' command
    print("\nSimulating: delete 2")
    handle_delete(service, ["2"])
    
    # Final view
    print("\nSimulating: view")
    handle_view(service, [])


if __name__ == "__main__":
    test_todo_service()
    test_todo_item_model()
    simulate_cli_commands()
    
    print("\nAll tests completed successfully!")