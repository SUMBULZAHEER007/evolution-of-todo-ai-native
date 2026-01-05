"""
Unit tests for the Task model in the In-Memory Todo Console Application.
"""

import unittest
from src.models.task import Task


class TestTask(unittest.TestCase):
    """
    Unit tests for the Task class.
    """
    
    def test_task_creation_valid(self):
        """Test creating a task with valid parameters."""
        task = Task(1, "Test Title", "Test Description")
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Test Title")
        self.assertEqual(task.description, "Test Description")
        self.assertFalse(task.completed)
    
    def test_task_creation_without_description(self):
        """Test creating a task without a description."""
        task = Task(1, "Test Title")
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Test Title")
        self.assertIsNone(task.description)
        self.assertFalse(task.completed)
    
    def test_task_creation_id_negative(self):
        """Test creating a task with a negative ID."""
        with self.assertRaises(ValueError):
            Task(-1, "Test Title")
    
    def test_task_creation_id_zero(self):
        """Test creating a task with ID zero."""
        with self.assertRaises(ValueError):
            Task(0, "Test Title")
    
    def test_task_creation_id_not_integer(self):
        """Test creating a task with a non-integer ID."""
        with self.assertRaises(ValueError):
            Task("invalid", "Test Title")
    
    def test_task_creation_empty_title(self):
        """Test creating a task with an empty title."""
        with self.assertRaises(ValueError):
            Task(1, "")
    
    def test_task_creation_whitespace_title(self):
        """Test creating a task with a whitespace-only title."""
        with self.assertRaises(ValueError):
            Task(1, "   ")
    
    def test_task_creation_none_title(self):
        """Test creating a task with a None title."""
        with self.assertRaises(ValueError):
            Task(1, None)
    
    def test_mark_complete(self):
        """Test marking a task as complete."""
        task = Task(1, "Test Title")
        self.assertFalse(task.completed)
        task.mark_complete()
        self.assertTrue(task.completed)
    
    def test_mark_incomplete(self):
        """Test marking a task as incomplete."""
        task = Task(1, "Test Title")
        task.mark_complete()
        self.assertTrue(task.completed)
        task.mark_incomplete()
        self.assertFalse(task.completed)
    
    def test_update_title_valid(self):
        """Test updating a task's title with a valid value."""
        task = Task(1, "Original Title")
        task.update_title("New Title")
        self.assertEqual(task.title, "New Title")
    
    def test_update_title_empty(self):
        """Test updating a task's title with an empty value."""
        task = Task(1, "Original Title")
        with self.assertRaises(ValueError):
            task.update_title("")
    
    def test_update_title_whitespace(self):
        """Test updating a task's title with a whitespace-only value."""
        task = Task(1, "Original Title")
        with self.assertRaises(ValueError):
            task.update_title("   ")
    
    def test_update_description(self):
        """Test updating a task's description."""
        task = Task(1, "Test Title", "Original Description")
        task.update_description("New Description")
        self.assertEqual(task.description, "New Description")
    
    def test_update_description_none(self):
        """Test updating a task's description to None."""
        task = Task(1, "Test Title", "Original Description")
        task.update_description(None)
        self.assertIsNone(task.description)
    
    def test_update_description_empty_string(self):
        """Test updating a task's description to an empty string."""
        task = Task(1, "Test Title", "Original Description")
        task.update_description("")
        self.assertEqual(task.description, "")
    
    def test_to_dict(self):
        """Test converting a task to a dictionary."""
        task = Task(1, "Test Title", "Test Description")
        task.mark_complete()
        expected_dict = {
            'id': 1,
            'title': 'Test Title',
            'description': 'Test Description',
            'completed': True
        }
        self.assertEqual(task.to_dict(), expected_dict)
    
    def test_str_representation(self):
        """Test the string representation of a task."""
        task = Task(1, "Test Title", "Test Description")
        expected_str = "[○] 1. Test Title - Test Description"
        self.assertEqual(str(task), expected_str)
        
        task.mark_complete()
        expected_str_completed = "[✓] 1. Test Title - Test Description"
        self.assertEqual(str(task), expected_str_completed)
    
    def test_str_representation_no_description(self):
        """Test the string representation of a task without description."""
        task = Task(1, "Test Title")
        expected_str = "[○] 1. Test Title"
        self.assertEqual(str(task), expected_str)


if __name__ == '__main__':
    unittest.main()