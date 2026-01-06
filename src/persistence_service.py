import json
import os
from pathlib import Path

class PersistenceService:
    def __init__(self, file_path):
        self.file_path = Path(file_path)
        # Create parent directory if it doesn't exist
        self.file_path.parent.mkdir(parents=True, exist_ok=True)
    
    def save_tasks(self, tasks):
        # Write to a temporary file first for atomic operation
        temp_path = self.file_path.with_suffix(self.file_path.suffix + '.tmp')
        
        try:
            with open(temp_path, 'w', encoding='utf-8') as f:
                json.dump(tasks, f, ensure_ascii=False, indent=2)
            # Atomically replace the original file with the temporary file
            temp_path.replace(self.file_path)
        except Exception as e:
            # Clean up temp file if something goes wrong
            if temp_path.exists():
                temp_path.unlink()
            raise e
    
    def load_tasks(self):
        if not self.file_path.exists():
            # Return empty list if file doesn't exist
            return []
        
        try:
            with open(self.file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                if not content.strip():
                    # If file is empty, return empty list
                    return []
                tasks = json.loads(content)
                
                # Validate that tasks is a list
                if not isinstance(tasks, list):
                    raise ValueError("File does not contain a valid task list")
                
                # Validate each task has required fields
                for task in tasks:
                    if not isinstance(task, dict):
                        raise ValueError("Invalid task format in file")
                    required_fields = ['id', 'title', 'completed', 'created_at']
                    for field in required_fields:
                        if field not in task:
                            raise ValueError(f"Missing required field '{field}' in task")
                
                return tasks
        except json.JSONDecodeError:
            # If JSON is corrupted, return empty list
            return []
        except Exception:
            # For any other error, return empty list
            return []