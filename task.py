from datetime import datetime
from enum import Enum


class TaskStatus(Enum):
    INCOMPLETE = "Incomplete"
    COMPLETE = "Complete"


class Task:
    def __init__(self, description, status=TaskStatus.INCOMPLETE, created_date=None):
        self.description = description
        self.status = status
        self.created_date = created_date or datetime.now()
        self.completed_date = None

    def mark_complete(self):
        """Mark task as complete"""
        self.status = TaskStatus.COMPLETE
        self.completed_date = datetime.now()

    def mark_incomplete(self):
        """Mark task as incomplete"""
        self.status = TaskStatus.INCOMPLETE
        self.completed_date = None

    def edit_description(self, new_description):
        """Edit task description"""
        self.description = new_description

    def __str__(self):
        status_symbol = "✓" if self.status == TaskStatus.COMPLETE else "○"
        return f"{status_symbol} {self.description}"

    def to_dict(self):
        """Convert task to dictionary for saving"""
        return {
            'description': self.description,
            'status': self.status.value,
            'created_date': self.created_date.isoformat(),
            'completed_date': self.completed_date.isoformat() if self.completed_date else None
        }

    @classmethod
    def from_dict(cls, data):
        """Create task from dictionary"""
        task = cls(
            description=data['description'],
            status=TaskStatus(data['status']),
            created_date=datetime.fromisoformat(data['created_date'])
        )
        if data['completed_date']:
            task.completed_date = datetime.fromisoformat(data['completed_date'])
        return task