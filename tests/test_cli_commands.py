import sys
import os
# Add the project root to the path so we can import modules
sys.path.insert(0, os.path.abspath('.'))

import pytest
from io import StringIO
from unittest.mock import patch
from src.main import parse_command, handle_add, handle_view, handle_update, handle_delete, handle_complete
from src.services.todo_service import TodoService


class TestCLICommands:
    """Test suite for the CLI command handlers"""

    def setup_method(self):
        """Set up fresh test environment before each test"""
        # Create a fresh service instance for each test
        self.service = TodoService()

    def test_parse_command_add(self):
        """Test parsing an add command"""
        command, args = parse_command("add Buy groceries")
        
        assert command == "add"
        assert args == ["Buy", "groceries"]

    def test_parse_command_view(self):
        """Test parsing a view command"""
        command, args = parse_command("view")
        
        assert command == "view"
        assert args == []

    def test_parse_command_update(self):
        """Test parsing an update command"""
        command, args = parse_command("update 1 New title")
        
        assert command == "update"
        assert args == ["1", "New", "title"]

    def test_parse_command_empty(self):
        """Test parsing an empty command"""
        command, args = parse_command("")
        
        assert command == ""
        assert args == []

    def test_handle_add(self, capsys):
        """Test the add command handler - first arg is title, second is description"""
        result = handle_add(self.service, ["Buy", "groceries"])

        # Capture printed output
        captured = capsys.readouterr()

        assert result == 0
        assert "Task added successfully with ID: 1" in captured.out

        # Verify the task was actually added: first arg is title, second is description
        tasks = self.service.get_all_tasks()
        assert len(tasks) == 1
        assert tasks[0].title == "Buy"
        assert tasks[0].description == "groceries"

    def test_handle_add_with_description(self, capsys):
        """Test the add command handler with title and description"""
        result = handle_add(self.service, ["Buy", "groceries", "Milk, bread, eggs"])

        # Capture printed output
        captured = capsys.readouterr()

        assert result == 0
        assert "Task added successfully with ID: 1" in captured.out

        # Verify the task was actually added with description
        tasks = self.service.get_all_tasks()
        assert len(tasks) == 1
        assert tasks[0].title == "Buy groceries"
        assert tasks[0].description == "Milk, bread, eggs"

    def test_handle_add_no_title(self, capsys):
        """Test the add command handler with no title"""
        result = handle_add(self.service, [])
        
        # Capture printed output
        captured = capsys.readouterr()
        
        assert result == 1
        assert "Error: Task title is required" in captured.out

    def test_handle_view_empty(self, capsys):
        """Test the view command handler with no tasks"""
        result = handle_view(self.service, [])
        
        # Capture printed output
        captured = capsys.readouterr()
        
        assert result == 0
        assert "No tasks found." in captured.out

    def test_handle_view_with_tasks(self, capsys):
        """Test the view command handler with tasks"""
        # Add a task first
        self.service.add_task("Buy groceries", "Milk, bread, eggs")
        
        result = handle_view(self.service, [])
        
        # Capture printed output
        captured = capsys.readouterr()
        
        assert result == 0
        assert "ID\tStatus\tTitle" in captured.out
        assert "1\tO\tBuy groceries" in captured.out
        assert "Description: Milk, bread, eggs" in captured.out

    def test_handle_update(self, capsys):
        """Test the update command handler"""
        # Add a task first
        task = self.service.add_task("Buy groceries", "Milk, bread, eggs")
        
        result = handle_update(self.service, [str(task.id), "Buy", "different", "items"])
        
        # Capture printed output
        captured = capsys.readouterr()
        
        assert result == 0
        assert f"Task {task.id} updated successfully" in captured.out
        
        # Verify the task was actually updated
        updated_task = self.service.get_task_by_id(task.id)
        assert updated_task.title == "Buy different items"

    def test_handle_update_invalid_id(self, capsys):
        """Test the update command handler with invalid ID"""
        result = handle_update(self.service, ["abc", "New", "title"])
        
        # Capture printed output
        captured = capsys.readouterr()
        
        assert result == 1
        assert "Error: Task ID must be a number" in captured.out

    def test_handle_update_no_args(self, capsys):
        """Test the update command handler with no arguments"""
        result = handle_update(self.service, [])
        
        # Capture printed output
        captured = capsys.readouterr()
        
        assert result == 1
        assert "Error: Task ID and new title are required" in captured.out

    def test_handle_update_task_not_found(self, capsys):
        """Test the update command handler with non-existent task ID"""
        result = handle_update(self.service, ["99", "New", "title"])

        # Capture printed output
        captured = capsys.readouterr()

        assert result == 1
        assert "Error: Task with ID 99 not found" in captured.err

    def test_handle_delete(self, capsys):
        """Test the delete command handler"""
        # Add a task first
        task = self.service.add_task("Buy groceries", "Milk, bread, eggs")
        
        result = handle_delete(self.service, [str(task.id)])
        
        # Capture printed output
        captured = capsys.readouterr()
        
        assert result == 0
        assert f"Task {task.id} deleted successfully" in captured.out
        
        # Verify the task was actually deleted
        assert self.service.get_task_by_id(task.id) is None

    def test_handle_delete_invalid_id(self, capsys):
        """Test the delete command handler with invalid ID"""
        result = handle_delete(self.service, ["abc"])
        
        # Capture printed output
        captured = capsys.readouterr()
        
        assert result == 1
        assert "Error: Task ID must be a number" in captured.out

    def test_handle_delete_no_args(self, capsys):
        """Test the delete command handler with no arguments"""
        result = handle_delete(self.service, [])
        
        # Capture printed output
        captured = capsys.readouterr()
        
        assert result == 1
        assert "Error: Task ID is required" in captured.out

    def test_handle_delete_task_not_found(self, capsys):
        """Test the delete command handler with non-existent task ID"""
        result = handle_delete(self.service, ["99"])

        # Capture printed output
        captured = capsys.readouterr()

        assert result == 1
        assert "Error: Task with ID 99 not found" in captured.err

    def test_handle_complete(self, capsys):
        """Test the complete command handler"""
        # Add a task first
        task = self.service.add_task("Buy groceries", "Milk, bread, eggs")
        
        result = handle_complete(self.service, [str(task.id)])
        
        # Capture printed output
        captured = capsys.readouterr()
        
        assert result == 0
        assert f"Task {task.id} marked as complete" in captured.out
        
        # Verify the task was actually marked as complete
        completed_task = self.service.get_task_by_id(task.id)
        assert completed_task.completed == True

    def test_handle_complete_invalid_id(self, capsys):
        """Test the complete command handler with invalid ID"""
        result = handle_complete(self.service, ["abc"])
        
        # Capture printed output
        captured = capsys.readouterr()
        
        assert result == 1
        assert "Error: Task ID must be a number" in captured.out

    def test_handle_complete_no_args(self, capsys):
        """Test the complete command handler with no arguments"""
        result = handle_complete(self.service, [])
        
        # Capture printed output
        captured = capsys.readouterr()
        
        assert result == 1
        assert "Error: Task ID is required" in captured.out

    def test_handle_complete_task_not_found(self, capsys):
        """Test the complete command handler with non-existent task ID"""
        result = handle_complete(self.service, ["99"])

        # Capture printed output
        captured = capsys.readouterr()

        assert result == 1
        assert "Error: Task with ID 99 not found" in captured.err