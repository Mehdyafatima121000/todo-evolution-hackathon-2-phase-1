import sys
import os
# Add the project root to the path so we can import main
sys.path.insert(0, os.path.abspath('.'))

import main
import pytest


class TestTaskCompletion:
    """Test suite for the task completion functionality"""
    
    def setup_method(self):
        """Set up fresh test environment before each test"""
        # Reset the global state for consistent testing
        main.tasks = {}
        main.next_task_id = 1
        # Add some sample tasks
        main.add_task("Test task 1", "Description for task 1")
        main.add_task("Test task 2", "Description for task 2")
    
    def test_toggle_valid_task(self):
        """Test successful toggling of a valid task"""
        # Initially task 1 should be incomplete
        assert main.tasks[1]["completed"] == False
        
        # Toggle task 1
        result = main.toggle_task_status(1)
        
        # Check that the result is successful
        assert result["success"] == True
        assert result["message"] == "Task 1 marked as completed"
        assert result["new_status"] == "completed"
        
        # Check that the task status was actually updated
        assert main.tasks[1]["completed"] == True
        
        # Toggle the same task again
        result2 = main.toggle_task_status(1)
        
        # Check that it's now pending
        assert result2["success"] == True
        assert result2["message"] == "Task 1 marked as pending"
        assert result2["new_status"] == "pending"
        assert main.tasks[1]["completed"] == False

    def test_toggle_nonexistent_task(self):
        """Test toggling a task that doesn't exist"""
        result = main.toggle_task_status(99)
        
        assert result["success"] == False
        assert result["message"] == "Error: Task with ID 99 does not exist"
        assert result["new_status"] is None

    def test_toggle_invalid_id_format(self):
        """Test toggling with an invalid ID format (non-numeric)"""
        result = main.toggle_task_status("abc")
        
        assert result["success"] == False
        assert result["message"] == "Error: Task ID must be a number"
        assert result["new_status"] is None

    def test_toggle_negative_id(self):
        """Test toggling with a negative ID"""
        result = main.toggle_task_status(-1)
        
        assert result["success"] == False
        assert result["message"] == "Error: Task with ID -1 does not exist"
        assert result["new_status"] is None

    def test_toggle_zero_id(self):
        """Test toggling with ID 0 (which shouldn't exist)"""
        result = main.toggle_task_status(0)
        
        assert result["success"] == False
        assert result["message"] == "Error: Task with ID 0 does not exist"
        assert result["new_status"] is None

    def test_handle_complete_command_valid(self, capsys):
        """Test the handle_complete_command function with valid input"""
        # Capture printed output
        main.handle_complete_command(1)
        
        # Get the captured output
        captured = capsys.readouterr()
        
        # Verify the output
        assert "Task 1 marked as completed" in captured.out
        
        # Verify the task status was updated
        assert main.tasks[1]["completed"] == True

    def test_handle_toggle_command_valid(self, capsys):
        """Test the handle_toggle_command function with valid input"""
        # Capture printed output
        main.handle_toggle_command(1)
        
        # Get the captured output
        captured = capsys.readouterr()
        
        # Verify the output
        assert "Task 1 marked as completed" in captured.out
        
        # Verify the task status was updated
        assert main.tasks[1]["completed"] == True

    def test_toggle_back_to_pending(self, capsys):
        """Test toggling a task back to pending after it's completed"""
        # First complete the task
        main.handle_complete_command(1)
        captured = capsys.readouterr()
        assert "Task 1 marked as completed" in captured.out
        assert main.tasks[1]["completed"] == True
        
        # Then toggle it again to make it pending
        main.handle_toggle_command(1)
        captured = capsys.readouterr()
        assert "Task 1 marked as pending" in captured.out
        assert main.tasks[1]["completed"] == False