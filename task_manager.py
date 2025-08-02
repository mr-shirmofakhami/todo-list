import json
from typing import List
from task import Task, TaskStatus


class TaskManager:
    def __init__(self):
        self.tasks: List[Task] = []

    def add_task(self, description: str) -> Task:
        """Add a new task"""
        if not description.strip():
            raise ValueError("Task description cannot be empty")

        task = Task(description.strip())
        self.tasks.append(task)
        return task

    def delete_task(self, index: int) -> bool:
        """Delete a task by index"""
        if 0 <= index < len(self.tasks):
            del self.tasks[index]
            return True
        return False

    def edit_task(self, index: int, new_description: str) -> bool:
        """Edit a task description"""
        if 0 <= index < len(self.tasks) and new_description.strip():
            self.tasks[index].edit_description(new_description.strip())
            return True
        return False

    def mark_complete(self, index: int) -> bool:
        """Mark task as complete"""
        if 0 <= index < len(self.tasks):
            self.tasks[index].mark_complete()
            return True
        return False

    def mark_incomplete(self, index: int) -> bool:
        """Mark task as incomplete"""
        if 0 <= index < len(self.tasks):
            self.tasks[index].mark_incomplete()
            return True
        return False

    def get_tasks(self) -> List[Task]:
        """Get all tasks"""
        return self.tasks.copy()

    def get_task_count(self) -> dict:
        """Get task statistics"""
        total = len(self.tasks)
        completed = sum(1 for task in self.tasks if task.status == TaskStatus.COMPLETE)
        return {
            'total': total,
            'completed': completed,
            'incomplete': total - completed
        }

    def save_to_file(self, filename: str) -> bool:
        """Save tasks to JSON file"""
        try:
            data = [task.to_dict() for task in self.tasks]
            with open(filename, 'w', encoding='utf-8') as file:
                json.dump(data, file, indent=2, ensure_ascii=False)
            return True
        except Exception as e:
            print(f"Error saving tasks: {e}")
            return False

    def load_from_file(self, filename: str) -> bool:
        """Load tasks from JSON file"""
        try:
            with open(filename, 'r', encoding='utf-8') as file:
                data = json.load(file)

            self.tasks = [Task.from_dict(task_data) for task_data in data]
            return True
        except Exception as e:
            print(f"Error loading tasks: {e}")
            return False

    def clear_all_tasks(self) -> None:
        """Clear all tasks"""
        self.tasks.clear()