from datetime import datetime
import json

class TaskManager:
    def __init__(self, tasks=None):
        self.tasks = tasks if tasks is not None else []
        self.next_id = self._get_next_id()
    
    def _get_next_id(self):
        if not self.tasks:
            return 1
        return max(task['id'] for task in self.tasks) + 1
    
    def add_task(self, title):
        task = {
            'id': self.next_id,
            'title': title,
            'completed': False,
            'created_at': datetime.now().isoformat()
        }
        self.tasks.append(task)
        self.next_id += 1
        return task
    
    def get_tasks(self):
        return self.tasks
    
    def update_task(self, task_id, new_title):
        for task in self.tasks:
            if task['id'] == task_id:
                task['title'] = new_title
                return task
        return None
    
    def delete_task(self, task_id):
        for i, task in enumerate(self.tasks):
            if task['id'] == task_id:
                return self.tasks.pop(i)
        return None
    
    def toggle_task(self, task_id):
        for task in self.tasks:
            if task['id'] == task_id:
                task['completed'] = not task['completed']
                return task
        return None