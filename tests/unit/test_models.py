"""
Unit tests for the Task model and InMemoryTaskStorage.
"""

import pytest
from todo.models import Task, InMemoryTaskStorage


def test_task_creation():
    """Test creating a Task object with id, title, and completed status."""
    task = Task(id=1, title="Test task", completed=False)

    assert task.id == 1
    assert task.title == "Test task"
    assert task.completed is False


def test_task_creation_completed():
    """Test creating a Task object with completed status as True."""
    task = Task(id=1, title="Test task", completed=True)

    assert task.id == 1
    assert task.title == "Test task"
    assert task.completed is True


def test_storage_add_task():
    """Test adding a task to InMemoryTaskStorage."""
    storage = InMemoryTaskStorage()

    task = storage.add_task("Test task")

    assert task.id == 1
    assert task.title == "Test task"
    assert task.completed is False
    assert len(storage.get_all_tasks()) == 1


def test_storage_add_multiple_tasks():
    """Test adding multiple tasks to InMemoryTaskStorage."""
    storage = InMemoryTaskStorage()

    task1 = storage.add_task("First task")
    task2 = storage.add_task("Second task")

    assert task1.id == 1
    assert task2.id == 2
    assert len(storage.get_all_tasks()) == 2


def test_storage_get_all_tasks():
    """Test getting all tasks from InMemoryTaskStorage."""
    storage = InMemoryTaskStorage()
    storage.add_task("First task")
    storage.add_task("Second task")

    tasks = storage.get_all_tasks()

    assert len(tasks) == 2
    assert tasks[0].title == "First task"
    assert tasks[1].title == "Second task"


def test_storage_get_task_by_id():
    """Test getting a task by ID from InMemoryTaskStorage."""
    storage = InMemoryTaskStorage()
    storage.add_task("Test task")
    task2 = storage.add_task("Another task")

    task = storage.get_task_by_id(2)

    assert task.id == 2
    assert task.title == "Another task"


def test_storage_get_task_by_id_not_found():
    """Test getting a non-existent task by ID raises ValueError."""
    storage = InMemoryTaskStorage()
    storage.add_task("Test task")

    with pytest.raises(ValueError, match="Task with ID 999 not found"):
        storage.get_task_by_id(999)


def test_storage_update_task():
    """Test updating a task in InMemoryTaskStorage."""
    storage = InMemoryTaskStorage()
    original_task = storage.add_task("Original task")

    updated_task = storage.update_task(original_task.id, "Updated task")

    assert updated_task.id == 1
    assert updated_task.title == "Updated task"
    assert updated_task.completed is False


def test_storage_update_task_not_found():
    """Test updating a non-existent task raises ValueError."""
    storage = InMemoryTaskStorage()
    storage.add_task("Test task")

    with pytest.raises(ValueError, match="Task with ID 999 not found"):
        storage.update_task(999, "Updated task")


def test_storage_delete_task():
    """Test deleting a task from InMemoryTaskStorage."""
    storage = InMemoryTaskStorage()
    task1 = storage.add_task("First task")
    task2 = storage.add_task("Second task")

    result = storage.delete_task(task1.id)

    assert result is True
    assert len(storage.get_all_tasks()) == 1
    remaining_task = storage.get_all_tasks()[0]
    assert remaining_task.id == 2


def test_storage_delete_task_not_found():
    """Test deleting a non-existent task returns False."""
    storage = InMemoryTaskStorage()
    storage.add_task("Test task")

    result = storage.delete_task(999)

    assert result is False


def test_storage_mark_task_complete():
    """Test marking a task as complete in InMemoryTaskStorage."""
    storage = InMemoryTaskStorage()
    task = storage.add_task("Test task")

    completed_task = storage.mark_task_complete(task.id)

    assert completed_task.completed is True


def test_storage_mark_task_complete_not_found():
    """Test marking a non-existent task as complete raises ValueError."""
    storage = InMemoryTaskStorage()
    storage.add_task("Test task")

    with pytest.raises(ValueError, match="Task with ID 999 not found"):
        storage.mark_task_complete(999)