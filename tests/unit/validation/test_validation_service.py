"""
Unit tests for the validation service module.
"""
import pytest
from src.validation_service import (
    validate_task_title,
    validate_task_id_exists,
    validate_duplicate_title,
    get_confirmation,
    validate_task_operation,
    Task
)


class TestValidateTaskTitle:
    """Test cases for validate_task_title function."""
    
    def test_valid_title(self):
        """Test that a valid title passes validation."""
        is_valid, error_msg = validate_task_title("Valid task title")
        assert is_valid is True
        assert error_msg == ""
    
    def test_empty_title(self):
        """Test that an empty title fails validation."""
        is_valid, error_msg = validate_task_title("")
        assert is_valid is False
        assert error_msg == "Error: Task title cannot be empty"
    
    def test_whitespace_only_title(self):
        """Test that a whitespace-only title fails validation."""
        is_valid, error_msg = validate_task_title("   ")
        assert is_valid is False
        assert error_msg == "Error: Task title cannot contain only whitespace"
    
    def test_long_title(self):
        """Test that a very long title fails validation."""
        long_title = "t" * 1001  # 1001 characters
        is_valid, error_msg = validate_task_title(long_title)
        assert is_valid is False
        assert error_msg == "Error: Task title is too long (maximum 1000 characters)"


class TestValidateTaskIdExists:
    """Test cases for validate_task_id_exists function."""
    
    def test_existing_task_id(self):
        """Test that an existing task ID passes validation."""
        tasks = [
            Task(1, "Task 1", False, "2023-01-01"),
            Task(2, "Task 2", True, "2023-01-02")
        ]
        is_valid, error_msg = validate_task_id_exists(1, tasks)
        assert is_valid is True
        assert error_msg == ""
    
    def test_nonexistent_task_id(self):
        """Test that a non-existent task ID fails validation."""
        tasks = [
            Task(1, "Task 1", False, "2023-01-01"),
            Task(2, "Task 2", True, "2023-01-02")
        ]
        is_valid, error_msg = validate_task_id_exists(5, tasks)
        assert is_valid is False
        assert error_msg == "Error: Task with ID 5 does not exist"
    
    def test_negative_task_id(self):
        """Test that a negative task ID fails validation."""
        tasks = [
            Task(1, "Task 1", False, "2023-01-01"),
            Task(2, "Task 2", True, "2023-01-02")
        ]
        is_valid, error_msg = validate_task_id_exists(-1, tasks)
        assert is_valid is False
        assert error_msg == "Error: Task ID must be a positive integer, got -1"
    
    def test_zero_task_id(self):
        """Test that a zero task ID fails validation."""
        tasks = [
            Task(1, "Task 1", False, "2023-01-01"),
            Task(2, "Task 2", True, "2023-01-02")
        ]
        is_valid, error_msg = validate_task_id_exists(0, tasks)
        assert is_valid is False
        assert error_msg == "Error: Task ID must be a positive integer, got 0"


class TestValidateDuplicateTitle:
    """Test cases for validate_duplicate_title function."""
    
    def test_unique_title(self):
        """Test that a unique title passes validation."""
        tasks = [
            Task(1, "Task 1", False, "2023-01-01"),
            Task(2, "Task 2", True, "2023-01-02")
        ]
        is_valid, error_msg = validate_duplicate_title("New Task", tasks)
        assert is_valid is True
        assert error_msg == ""
    
    def test_duplicate_title(self):
        """Test that a duplicate title fails validation."""
        tasks = [
            Task(1, "Task 1", False, "2023-01-01"),
            Task(2, "Task 2", True, "2023-01-02")
        ]
        is_valid, error_msg = validate_duplicate_title("Task 1", tasks)
        assert is_valid is False
        assert error_msg == "Error: Task with title 'Task 1' already exists"


class TestValidateTaskOperation:
    """Test cases for validate_task_operation function."""
    
    def test_add_operation_with_valid_title(self):
        """Test that an add operation with a valid title passes validation."""
        tasks = []
        params = {"title": "Valid task title"}
        is_valid, error_msg = validate_task_operation("add", params, tasks)
        assert is_valid is True
        assert error_msg == ""
    
    def test_add_operation_with_invalid_title(self):
        """Test that an add operation with an invalid title fails validation."""
        tasks = []
        params = {"title": ""}
        is_valid, error_msg = validate_task_operation("add", params, tasks)
        assert is_valid is False
        assert error_msg == "Error: Task title cannot be empty"
    
    def test_update_operation_with_valid_params(self):
        """Test that an update operation with valid params passes validation."""
        tasks = [Task(1, "Task 1", False, "2023-01-01")]
        params = {"id": 1, "title": "Updated task title"}
        is_valid, error_msg = validate_task_operation("update", params, tasks)
        assert is_valid is True
        assert error_msg == ""
    
    def test_update_operation_with_invalid_id(self):
        """Test that an update operation with invalid ID fails validation."""
        tasks = [Task(1, "Task 1", False, "2023-01-01")]
        params = {"id": 5, "title": "Updated task title"}
        is_valid, error_msg = validate_task_operation("update", params, tasks)
        assert is_valid is False
        assert error_msg == "Error: Task with ID 5 does not exist"
    
    def test_update_operation_with_invalid_title(self):
        """Test that an update operation with invalid title fails validation."""
        tasks = [Task(1, "Task 1", False, "2023-01-01")]
        params = {"id": 1, "title": ""}
        is_valid, error_msg = validate_task_operation("update", params, tasks)
        assert is_valid is False
        assert error_msg == "Error: Task title cannot be empty"
    
    def test_delete_operation_with_valid_id(self):
        """Test that a delete operation with valid ID passes validation."""
        tasks = [Task(1, "Task 1", False, "2023-01-01")]
        params = {"id": 1}
        is_valid, error_msg = validate_task_operation("delete", params, tasks)
        assert is_valid is True
        assert error_msg == ""
    
    def test_delete_operation_with_invalid_id(self):
        """Test that a delete operation with invalid ID fails validation."""
        tasks = [Task(1, "Task 1", False, "2023-01-01")]
        params = {"id": 5}
        is_valid, error_msg = validate_task_operation("delete", params, tasks)
        assert is_valid is False
        assert error_msg == "Error: Task with ID 5 does not exist"
    
    def test_toggle_operation_with_valid_id(self):
        """Test that a toggle operation with valid ID passes validation."""
        tasks = [Task(1, "Task 1", False, "2023-01-01")]
        params = {"id": 1}
        is_valid, error_msg = validate_task_operation("toggle", params, tasks)
        assert is_valid is True
        assert error_msg == ""
    
    def test_toggle_operation_with_invalid_id(self):
        """Test that a toggle operation with invalid ID fails validation."""
        tasks = [Task(1, "Task 1", False, "2023-01-01")]
        params = {"id": 5}
        is_valid, error_msg = validate_task_operation("toggle", params, tasks)
        assert is_valid is False
        assert error_msg == "Error: Task with ID 5 does not exist"
    
    def test_unknown_operation(self):
        """Test that an unknown operation fails validation."""
        tasks = []
        params = {}
        is_valid, error_msg = validate_task_operation("unknown", params, tasks)
        assert is_valid is False
        assert error_msg == "Error: Unknown operation 'unknown'"