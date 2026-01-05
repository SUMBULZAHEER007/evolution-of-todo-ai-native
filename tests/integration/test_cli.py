"""
Integration tests for the CLI functionality in the In-Memory Todo Console Application.
"""

import unittest
import sys
from io import StringIO
from unittest.mock import patch
from src.cli.main import add_task_cli, view_tasks_cli, mark_task_complete_cli, mark_task_incomplete_cli, update_task_cli, delete_task_cli
from src.services.task_service import TaskService


class TestCLIFunctions(unittest.TestCase):
    """
    Integration tests for the CLI functions.
    """
    
    def setUp(self):
        """Set up a fresh TaskService instance for each test."""
        self.task_service = TaskService()
    
    @patch('builtins.input')
    def test_add_task_cli_valid(self, mock_input):
        """Test adding a task via CLI with valid inputs."""
        # Mock user inputs: title and description
        mock_input.side_effect = ["Test Task", "Test Description"]
        
        # Capture printed output
        captured_output = StringIO()
        sys.stdout = captured_output
        
        # Call the function
        add_task_cli(self.task_service)
        
        # Restore stdout
        sys.stdout = sys.__stdout__
        
        # Verify the task was added
        tasks = self.task_service.get_all_tasks()
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0].title, "Test Task")
        self.assertEqual(tasks[0].description, "Test Description")
        
        # Verify the confirmation message was printed
        output = captured_output.getvalue()
        self.assertIn("Task added successfully!", output)
    
    @patch('builtins.input')
    def test_add_task_cli_without_description(self, mock_input):
        """Test adding a task via CLI without description."""
        # Mock user inputs: title and empty description
        mock_input.side_effect = ["Test Task", ""]
        
        # Capture printed output
        captured_output = StringIO()
        sys.stdout = captured_output
        
        # Call the function
        add_task_cli(self.task_service)
        
        # Restore stdout
        sys.stdout = sys.__stdout__
        
        # Verify the task was added without description
        tasks = self.task_service.get_all_tasks()
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0].title, "Test Task")
        self.assertIsNone(tasks[0].description)
    
    def test_view_tasks_cli_empty(self):
        """Test viewing tasks when the list is empty."""
        # Capture printed output
        captured_output = StringIO()
        sys.stdout = captured_output
        
        # Call the function
        view_tasks_cli(self.task_service)
        
        # Restore stdout
        sys.stdout = sys.__stdout__
        
        # Verify the appropriate message was printed
        output = captured_output.getvalue()
        self.assertIn("No tasks found", output)
    
    @patch('builtins.input')
    def test_view_tasks_cli_with_tasks(self, mock_input):
        """Test viewing tasks when the list has tasks."""
        # Add some tasks
        self.task_service.add_task("Task 1", "Description 1")
        self.task_service.add_task("Task 2")
        
        # Mock user input for adding another task
        mock_input.side_effect = ["Task 3", "Description 3"]
        
        # Add another task via CLI
        captured_output = StringIO()
        sys.stdout = captured_output
        add_task_cli(self.task_service)
        sys.stdout = sys.__stdout__
        
        # Now view all tasks
        captured_output = StringIO()
        sys.stdout = captured_output
        view_tasks_cli(self.task_service)
        sys.stdout = sys.__stdout__
        
        # Verify all tasks are displayed
        output = captured_output.getvalue()
        self.assertIn("Task 1", output)
        self.assertIn("Task 2", output)
        self.assertIn("Task 3", output)
        self.assertIn("Description 1", output)
        self.assertIn("Description 3", output)
    
    @patch('builtins.input')
    def test_mark_task_complete_cli(self, mock_input):
        """Test marking a task as complete via CLI."""
        # Add a task first
        task = self.task_service.add_task("Test Task")
        task_id = task.id
        
        # Mock user input for task ID
        mock_input.return_value = str(task_id)
        
        # Capture printed output
        captured_output = StringIO()
        sys.stdout = captured_output
        
        # Call the function
        mark_task_complete_cli(self.task_service)
        
        # Restore stdout
        sys.stdout = sys.__stdout__
        
        # Verify the task is marked as complete
        updated_task = self.task_service.get_task_by_id(task_id)
        self.assertTrue(updated_task.completed)
        
        # Verify the confirmation message was printed
        output = captured_output.getvalue()
        self.assertIn("marked as complete successfully", output)
    
    @patch('builtins.input')
    def test_mark_task_incomplete_cli(self, mock_input):
        """Test marking a task as incomplete via CLI."""
        # Add a task and mark it as complete first
        task = self.task_service.add_task("Test Task")
        task_id = task.id
        self.task_service.mark_task_complete(task_id)
        
        # Verify it's complete
        completed_task = self.task_service.get_task_by_id(task_id)
        self.assertTrue(completed_task.completed)
        
        # Mock user input for task ID
        mock_input.return_value = str(task_id)
        
        # Capture printed output
        captured_output = StringIO()
        sys.stdout = captured_output
        
        # Call the function
        mark_task_incomplete_cli(self.task_service)
        
        # Restore stdout
        sys.stdout = sys.__stdout__
        
        # Verify the task is marked as incomplete
        updated_task = self.task_service.get_task_by_id(task_id)
        self.assertFalse(updated_task.completed)
        
        # Verify the confirmation message was printed
        output = captured_output.getvalue()
        self.assertIn("marked as incomplete successfully", output)
    
    @patch('builtins.input')
    def test_update_task_cli(self, mock_input):
        """Test updating a task via CLI."""
        # Add a task first
        task = self.task_service.add_task("Original Title", "Original Description")
        task_id = task.id
        
        # Mock user inputs: task ID, new title, new description
        mock_input.side_effect = [str(task_id), "New Title", "New Description"]
        
        # Capture printed output
        captured_output = StringIO()
        sys.stdout = captured_output
        
        # Call the function
        update_task_cli(self.task_service)
        
        # Restore stdout
        sys.stdout = sys.__stdout__
        
        # Verify the task was updated
        updated_task = self.task_service.get_task_by_id(task_id)
        self.assertEqual(updated_task.title, "New Title")
        self.assertEqual(updated_task.description, "New Description")
        
        # Verify the confirmation message was printed
        output = captured_output.getvalue()
        self.assertIn("updated successfully", output)
    
    @patch('builtins.input')
    def test_delete_task_cli(self, mock_input):
        """Test deleting a task via CLI."""
        # Add a task first
        task = self.task_service.add_task("Test Task")
        task_id = task.id
        
        # Verify the task exists
        self.assertIsNotNone(self.task_service.get_task_by_id(task_id))
        
        # Mock user inputs: task ID, confirmation
        mock_input.side_effect = [str(task_id), "y"]
        
        # Capture printed output
        captured_output = StringIO()
        sys.stdout = captured_output
        
        # Call the function
        delete_task_cli(self.task_service)
        
        # Restore stdout
        sys.stdout = sys.__stdout__
        
        # Verify the task was deleted
        self.assertIsNone(self.task_service.get_task_by_id(task_id))
        
        # Verify the confirmation message was printed
        output = captured_output.getvalue()
        self.assertIn("deleted successfully", output)


if __name__ == '__main__':
    unittest.main()