import sys
import os
# Add the project root to the path so we can import modules
sys.path.insert(0, os.path.abspath('.'))

import pytest
from src.services.todo_service import TodoService
from src.models.todo_item import TodoItem


class TestTodoService:
    """Test suite for the TodoService functionality"""

    def setup_method(self):
        """Set up fresh test environment before each test"""
        # Create a fresh service instance for each test
        self.service = TodoService()

    def test_add_task(self):
        """Test adding a new task"""
        task = self.service.add_task("Test task", "Description for test task")
        
        assert task.id == 1
        assert task.title == "Test task"
        assert task.description == "Description for test task"
        assert task.completed == False

    def test_add_task_without_description(self):
        """Test adding a task without description"""
        task = self.service.add_task("Test task")
        
        assert task.id == 1
        assert task.title == "Test task"
        assert task.description is None
        assert task.completed == False

    def test_get_all_tasks(self):
        """Test getting all tasks"""
        task1 = self.service.add_task("Test task 1", "Description 1")
        task2 = self.service.add_task("Test task 2", "Description 2")
        
        tasks = self.service.get_all_tasks()
        
        assert len(tasks) == 2
        assert tasks[0].id == 1
        assert tasks[1].id == 2

    def test_get_task_by_id(self):
        """Test getting a specific task by ID"""
        task = self.service.add_task("Test task", "Description")
        
        retrieved_task = self.service.get_task_by_id(task.id)
        
        assert retrieved_task is not None
        assert retrieved_task.id == task.id
        assert retrieved_task.title == task.title
        assert retrieved_task.description == task.description

    def test_get_task_by_id_not_found(self):
        """Test getting a task that doesn't exist"""
        retrieved_task = self.service.get_task_by_id(99)
        
        assert retrieved_task is None

    def test_update_task(self):
        """Test updating a task"""
        task = self.service.add_task("Original task", "Original description")
        
        success = self.service.update_task(task.id, "Updated task", "Updated description")
        
        assert success == True
        
        updated_task = self.service.get_task_by_id(task.id)
        assert updated_task.title == "Updated task"
        assert updated_task.description == "Updated description"

    def test_update_task_not_found(self):
        """Test updating a task that doesn't exist"""
        success = self.service.update_task(99, "Updated task", "Updated description")
        
        assert success == False

    def test_delete_task(self):
        """Test deleting a task"""
        task = self.service.add_task("Test task", "Description")
        
        success = self.service.delete_task(task.id)
        
        assert success == True
        assert self.service.get_task_by_id(task.id) is None

    def test_delete_task_not_found(self):
        """Test deleting a task that doesn't exist"""
        success = self.service.delete_task(99)
        
        assert success == False

    def test_mark_completed(self):
        """Test marking a task as completed"""
        task = self.service.add_task("Test task", "Description")
        
        success = self.service.mark_completed(task.id)
        
        assert success == True
        assert task.completed == True

    def test_mark_completed_not_found(self):
        """Test marking a task as completed that doesn't exist"""
        success = self.service.mark_completed(99)
        
        assert success == False


class TestTodoItem:
    """Test suite for the TodoItem model"""
    
    def test_create_todo_item(self):
        """Test creating a new TodoItem"""
        task = TodoItem(1, "Test task", "Test description")
        
        assert task.id == 1
        assert task.title == "Test task"
        assert task.description == "Test description"
        assert task.completed == False
        assert task.created_timestamp is not None

    def test_create_todo_item_without_description(self):
        """Test creating a TodoItem without description"""
        task = TodoItem(1, "Test task")
        
        assert task.id == 1
        assert task.title == "Test task"
        assert task.description is None
        assert task.completed == False

    def test_create_todo_item_empty_title_error(self):
        """Test creating a TodoItem with empty title raises ValueError"""
        with pytest.raises(ValueError):
            TodoItem(1, "")

    def test_create_todo_item_whitespace_title_error(self):
        """Test creating a TodoItem with whitespace-only title raises ValueError"""
        with pytest.raises(ValueError):
            TodoItem(1, "   ")

    def test_mark_completed(self):
        """Test marking a task as completed"""
        task = TodoItem(1, "Test task")
        
        assert task.completed == False
        task.mark_completed()
        assert task.completed == True

    def test_update_title(self):
        """Test updating the task title"""
        task = TodoItem(1, "Original title")
        
        task.update_title("New title")
        assert task.title == "New title"

    def test_update_title_empty_error(self):
        """Test updating title with empty string raises ValueError"""
        task = TodoItem(1, "Original title")
        
        with pytest.raises(ValueError):
            task.update_title("")

    def test_update_title_whitespace_error(self):
        """Test updating title with whitespace-only string raises ValueError"""
        task = TodoItem(1, "Original title")
        
        with pytest.raises(ValueError):
            task.update_title("   ")

    def test_update_description(self):
        """Test updating the task description"""
        task = TodoItem(1, "Test task", "Original description")
        
        task.update_description("New description")
        assert task.description == "New description"

    def test_string_representation(self):
        """Test string representation of TodoItem"""
        task = TodoItem(1, "Test task")
        
        # Initially not completed
        str_repr = str(task)
        assert "[O]" in str_repr
        assert "1: Test task" in str_repr
        
        # After marking completed
        task.mark_completed()
        str_repr = str(task)
        assert "[X]" in str_repr
        assert "1: Test task" in str_repr

    def test_repr_representation(self):
        """Test developer-friendly representation of TodoItem"""
        task = TodoItem(1, "Test task")
        
        repr_str = repr(task)
        assert "TodoItem(id=1, title='Test task', completed=False)" in repr_str
        
        task.mark_completed()
        repr_str = repr(task)
        assert "TodoItem(id=1, title='Test task', completed=True)" in repr_str