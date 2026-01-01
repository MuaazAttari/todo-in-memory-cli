"""
Business logic layer for the Todo application.
"""

import logging
from typing import List
from .models import InMemoryTaskStorage, Task


# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class TodoService:
    """
    Service layer that handles business logic for todo operations.
    """
    def __init__(self, storage: InMemoryTaskStorage = None):
        self.storage = storage or InMemoryTaskStorage()

    def add_task(self, title: str) -> Task:
        """
        Add a new task with the given title.

        Args:
            title: The task description

        Returns:
            The created Task object

        Raises:
            ValueError: If title is empty or None
        """
        if not title or not title.strip():
            raise ValueError("Task title cannot be empty")

        task = self.storage.add_task(title.strip())
        logger.info(f"Added task with ID {task.id}: {task.title}")
        return task

    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks.

        Returns:
            List of all Task objects
        """
        tasks = self.storage.get_all_tasks()
        logger.info(f"Retrieved {len(tasks)} tasks")
        return tasks

    def update_task(self, task_id: int, title: str) -> Task:
        """
        Update an existing task's title.

        Args:
            task_id: The ID of the task to update
            title: The new title for the task

        Returns:
            The updated Task object

        Raises:
            ValueError: If task with given ID doesn't exist or title is empty
        """
        if not title or not title.strip():
            raise ValueError("Task title cannot be empty")

        task = self.storage.update_task(task_id, title.strip())
        logger.info(f"Updated task with ID {task.id}: {task.title}")
        return task

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id: The ID of the task to delete

        Returns:
            True if the task was deleted, False if it didn't exist

        Raises:
            ValueError: If task with given ID doesn't exist
        """
        if not self._task_exists(task_id):
            raise ValueError(f"Task with ID {task_id} not found")

        result = self.storage.delete_task(task_id)
        if result:
            logger.info(f"Deleted task with ID {task_id}")
        return result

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
        if not self._task_exists(task_id):
            raise ValueError(f"Task with ID {task_id} not found")

        task = self.storage.mark_task_complete(task_id)
        logger.info(f"Marked task with ID {task.id} as complete: {task.title}")
        return task

    def _task_exists(self, task_id: int) -> bool:
        """
        Check if a task with the given ID exists.

        Args:
            task_id: The ID to check

        Returns:
            True if the task exists, False otherwise
        """
        try:
            self.storage.get_task_by_id(task_id)
            return True
        except ValueError:
            return False