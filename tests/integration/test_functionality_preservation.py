"""
Integration test to verify that Phase 1 & 2 functionality is preserved for valid inputs.
"""
import pytest
import tempfile
import os
from src.task_manager import TaskManager
from src.persistence_service import PersistenceService


def test_phase_1_and_2_functionality_preserved():
    """Test that Phase 1 & 2 functionality works as expected with valid inputs."""
    # Create a temporary file for testing
    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.json') as tmp_file:
        tmp_filename = tmp_file.name
    
    try:
        # Initialize persistence service with temporary file
        persistence_service = PersistenceService(tmp_filename)
        
        # Load tasks (should be empty initially)
        tasks = persistence_service.load_tasks()
        assert tasks == []
        
        # Initialize task manager
        task_manager = TaskManager(tasks)
        
        # Test adding a task (Phase 1 functionality)
        task = task_manager.add_task("Test task")
        assert task['title'] == "Test task"
        assert task['completed'] is False
        assert 'id' in task
        assert 'created_at' in task
        
        # Save tasks (Phase 2 functionality)
        persistence_service.save_tasks(task_manager.get_tasks())
        
        # Load tasks again to verify persistence (Phase 2 functionality)
        loaded_tasks = persistence_service.load_tasks()
        assert len(loaded_tasks) == 1
        assert loaded_tasks[0]['title'] == "Test task"
        
        # Test updating a task (Phase 1 functionality)
        updated_task = task_manager.update_task(task['id'], "Updated test task")
        assert updated_task['title'] == "Updated test task"
        
        # Save and reload to verify persistence (Phase 2 functionality)
        persistence_service.save_tasks(task_manager.get_tasks())
        reloaded_tasks = persistence_service.load_tasks()
        assert len(reloaded_tasks) == 1
        assert reloaded_tasks[0]['title'] == "Updated test task"
        
        # Test toggling a task (Phase 1 functionality)
        toggled_task = task_manager.toggle_task(task['id'])
        assert toggled_task['completed'] is True
        
        # Save and reload to verify persistence (Phase 2 functionality)
        persistence_service.save_tasks(task_manager.get_tasks())
        final_tasks = persistence_service.load_tasks()
        assert len(final_tasks) == 1
        assert final_tasks[0]['completed'] is True
        
        # Test deleting a task (Phase 1 functionality)
        deleted_task = task_manager.delete_task(task['id'])
        assert deleted_task['id'] == task['id']
        
        # Save and reload to verify persistence (Phase 2 functionality)
        persistence_service.save_tasks(task_manager.get_tasks())
        after_deletion_tasks = persistence_service.load_tasks()
        assert len(after_deletion_tasks) == 0
        
    finally:
        # Clean up temporary file
        if os.path.exists(tmp_filename):
            os.remove(tmp_filename)


def test_multiple_tasks_operations():
    """Test operations with multiple tasks to ensure functionality is preserved."""
    # Create a temporary file for testing
    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.json') as tmp_file:
        tmp_filename = tmp_file.name
    
    try:
        # Initialize services
        persistence_service = PersistenceService(tmp_filename)
        task_manager = TaskManager(persistence_service.load_tasks())
        
        # Add multiple tasks
        task1 = task_manager.add_task("First task")
        task2 = task_manager.add_task("Second task")
        task3 = task_manager.add_task("Third task")
        
        # Verify all tasks exist
        tasks = task_manager.get_tasks()
        assert len(tasks) == 3
        
        # Toggle the middle task
        toggled_task = task_manager.toggle_task(task2['id'])
        assert toggled_task['completed'] is True
        
        # Update the first task
        updated_task = task_manager.update_task(task1['id'], "Updated first task")
        assert updated_task['title'] == "Updated first task"
        
        # Save and reload to verify persistence
        persistence_service.save_tasks(task_manager.get_tasks())
        loaded_tasks = persistence_service.load_tasks()
        assert len(loaded_tasks) == 3
        
        # Find and verify the updated and toggled tasks
        updated_found = False
        toggled_found = False
        for task in loaded_tasks:
            if task['id'] == task1['id']:
                assert task['title'] == "Updated first task"
                updated_found = True
            if task['id'] == task2['id']:
                assert task['completed'] is True
                toggled_found = True
        
        assert updated_found, "Updated task not found in persisted data"
        assert toggled_found, "Toggled task not found in persisted data"
        
    finally:
        # Clean up temporary file
        if os.path.exists(tmp_filename):
            os.remove(tmp_filename)