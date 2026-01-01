"""
Task data model for the Todo application.
"""

from dataclasses import dataclass
from typing import List


@dataclass
class Task:
    """
    Represents a single todo task.
    """
    id: int
    title: str
    completed: bool = False


class InMemoryTaskStorage:
    """
    In-memory storage for tasks using a list.
    """
    def __init__(self):
        self._tasks: List[Task] = []
        self._next_id: int = 1

    def add_task(self, title: str) -> Task:
        """
        Add a new task with a unique ID.

        Args:
            title: The task description

        Returns:
            The created Task object
        """
        task = Task(id=self._next_id, title=title, completed=False)
        self._tasks.append(task)
        self._next_id += 1
        return task

    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks.

        Returns:
            List of all Task objects
        """
        return self._tasks.copy()

    def get_task_by_id(self, task_id: int) -> Task:
        """
        Get a task by its ID.

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            The Task object

        Raises:
            ValueError: If task with given ID doesn't exist
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        raise ValueError(f"Task with ID {task_id} not found")

    def update_task(self, task_id: int, title: str) -> Task:
        """
        Update an existing task's title.

        Args:
            task_id: The ID of the task to update
            title: The new title for the task

        Returns:
            The updated Task object

        Raises:
            ValueError: If task with given ID doesn't exist
        """
        task = self.get_task_by_id(task_id)
        task.title = title
        return task

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id: The ID of the task to delete

        Returns:
            True if the task was deleted, False if it didn't exist
        """
        for i, task in enumerate(self._tasks):
            if task.id == task_id:
                del self._tasks[i]
                return True
        return False

    def mark_task_complete(self, task_id: int) -> Task:
        """
        Mark a task as complete.

        Args:
            task_id: The ID of the task to mark as complete

        Returns:
            The updated Task object

        Raises:
            ValueError: If task with given ID doesn't exist
        """
        task = self.get_task_by_id(task_id)
        task.completed = True
        return task