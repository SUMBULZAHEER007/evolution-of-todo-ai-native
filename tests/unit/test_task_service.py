"""
Unit tests for the TaskService in the In-Memory Todo Console Application.
"""

import unittest
from src.services.task_service import TaskService


class TestTaskService(unittest.TestCase):
    """
    Unit tests for the TaskService class.
    """
    
    def setUp(self):
        """Set up a fresh TaskService instance for each test."""
        self.task_service = TaskService()
    
    def test_add_task_valid(self):
        """Test adding a valid task."""
        task = self.task_service.add_task("Test Title", "Test Description")
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Test Title")
        self.assertEqual(task.description, "Test Description")
        self.assertFalse(task.completed)
        
        # Verify the task is in the list
        tasks = self.task_service.get_all_tasks()
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0].id, 1)
    
    def test_add_task_without_description(self):
        """Test adding a task without a description."""
        task = self.task_service.add_task("Test Title")
        self.assertEqual(task.title, "Test Title")
        self.assertIsNone(task.description)
    
    def test_add_task_empty_title(self):
        """Test adding a task with an empty title."""
        with self.assertRaises(ValueError):
            self.task_service.add_task("")
    
    def test_add_task_whitespace_title(self):
        """Test adding a task with a whitespace-only title."""
        with self.assertRaises(ValueError):
            self.task_service.add_task("   ")
    
    def test_get_all_tasks_empty(self):
        """Test getting all tasks when the list is empty."""
        tasks = self.task_service.get_all_tasks()
        self.assertEqual(len(tasks), 0)
    
    def test_get_all_tasks_with_tasks(self):
        """Test getting all tasks when the list has tasks."""
        self.task_service.add_task("Task 1")
        self.task_service.add_task("Task 2")
        
        tasks = self.task_service.get_all_tasks()
        self.assertEqual(len(tasks), 2)
        self.assertEqual(tasks[0].title, "Task 1")
        self.assertEqual(tasks[1].title, "Task 2")
    
    def test_get_task_by_id_found(self):
        """Test getting a task by its ID when it exists."""
        added_task = self.task_service.add_task("Test Title")
        task_id = added_task.id
        
        retrieved_task = self.task_service.get_task_by_id(task_id)
        self.assertIsNotNone(retrieved_task)
        self.assertEqual(retrieved_task.id, task_id)
        self.assertEqual(retrieved_task.title, "Test Title")
    
    def test_get_task_by_id_not_found(self):
        """Test getting a task by its ID when it doesn't exist."""
        retrieved_task = self.task_service.get_task_by_id(999)
        self.assertIsNone(retrieved_task)
    
    def test_update_task_title(self):
        """Test updating a task's title."""
        task = self.task_service.add_task("Original Title")
        task_id = task.id
        
        result = self.task_service.update_task(task_id, title="New Title")
        self.assertTrue(result)
        
        updated_task = self.task_service.get_task_by_id(task_id)
        self.assertEqual(updated_task.title, "New Title")
    
    def test_update_task_description(self):
        """Test updating a task's description."""
        task = self.task_service.add_task("Test Title", "Original Description")
        task_id = task.id
        
        result = self.task_service.update_task(task_id, description="New Description")
        self.assertTrue(result)
        
        updated_task = self.task_service.get_task_by_id(task_id)
        self.assertEqual(updated_task.description, "New Description")
    
    def test_update_task_both_fields(self):
        """Test updating both title and description of a task."""
        task = self.task_service.add_task("Original Title", "Original Description")
        task_id = task.id
        
        result = self.task_service.update_task(task_id, title="New Title", description="New Description")
        self.assertTrue(result)
        
        updated_task = self.task_service.get_task_by_id(task_id)
        self.assertEqual(updated_task.title, "New Title")
        self.assertEqual(updated_task.description, "New Description")
    
    def test_update_task_not_found(self):
        """Test updating a task that doesn't exist."""
        result = self.task_service.update_task(999, title="New Title")
        self.assertFalse(result)
    
    def test_update_task_invalid_title(self):
        """Test updating a task with an invalid title."""
        task = self.task_service.add_task("Original Title")
        task_id = task.id
        
        # This should not raise an exception but return False
        # Actually, the service should validate before updating
        # Let's test that the original task is unchanged
        original_title = task.title
        result = self.task_service.update_task(task_id, title="")
        self.assertFalse(result)  # Should return False when validation fails
        
        unchanged_task = self.task_service.get_task_by_id(task_id)
        self.assertEqual(unchanged_task.title, original_title)
    
    def test_delete_task_exists(self):
        """Test deleting a task that exists."""
        task = self.task_service.add_task("Test Title")
        task_id = task.id
        
        result = self.task_service.delete_task(task_id)
        self.assertTrue(result)
        
        # Verify the task is no longer in the list
        tasks = self.task_service.get_all_tasks()
        self.assertEqual(len(tasks), 0)
        
        # Verify the task can't be retrieved by ID
        retrieved_task = self.task_service.get_task_by_id(task_id)
        self.assertIsNone(retrieved_task)
    
    def test_delete_task_not_exists(self):
        """Test deleting a task that doesn't exist."""
        result = self.task_service.delete_task(999)
        self.assertFalse(result)
    
    def test_mark_task_complete(self):
        """Test marking a task as complete."""
        task = self.task_service.add_task("Test Title")
        task_id = task.id
        
        result = self.task_service.mark_task_complete(task_id)
        self.assertTrue(result)
        
        updated_task = self.task_service.get_task_by_id(task_id)
        self.assertTrue(updated_task.completed)
    
    def test_mark_task_complete_not_exists(self):
        """Test marking a non-existent task as complete."""
        result = self.task_service.mark_task_complete(999)
        self.assertFalse(result)
    
    def test_mark_task_incomplete(self):
        """Test marking a task as incomplete."""
        task = self.task_service.add_task("Test Title")
        task_id = task.id
        
        # First mark as complete
        self.task_service.mark_task_complete(task_id)
        completed_task = self.task_service.get_task_by_id(task_id)
        self.assertTrue(completed_task.completed)
        
        # Then mark as incomplete
        result = self.task_service.mark_task_incomplete(task_id)
        self.assertTrue(result)
        
        updated_task = self.task_service.get_task_by_id(task_id)
        self.assertFalse(updated_task.completed)
    
    def test_mark_task_incomplete_not_exists(self):
        """Test marking a non-existent task as incomplete."""
        result = self.task_service.mark_task_incomplete(999)
        self.assertFalse(result)
    
    def test_get_next_task_id(self):
        """Test getting the next available task ID."""
        # Initially, the next ID should be 1
        self.assertEqual(self.task_service.get_next_task_id(), 1)
        
        # Add a task, next ID should be 2
        self.task_service.add_task("Test Title")
        self.assertEqual(self.task_service.get_next_task_id(), 2)
        
        # Add another task, next ID should be 3
        self.task_service.add_task("Another Task")
        self.assertEqual(self.task_service.get_next_task_id(), 3)


if __name__ == '__main__':
    unittest.main()