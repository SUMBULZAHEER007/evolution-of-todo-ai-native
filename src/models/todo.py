from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Task:
    """
    Represents a todo task with an ID, title, optional description, completion status, and creation timestamp.
    """
    id: int
    title: str
    completed: bool = False
    description: Optional[str] = None
    created_at: datetime = None

    def __post_init__(self):
        """Set the creation timestamp if not provided."""
        if self.created_at is None:
            self.created_at = datetime.now()

    def __str__(self) -> str:
        """String representation of the task."""
        status = "✓" if self.completed else "○"
        return f"{status} [{self.id}] {self.title}"