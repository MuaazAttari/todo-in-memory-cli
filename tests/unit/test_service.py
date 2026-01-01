"""
Unit tests for the TodoService.
"""

import pytest
from todo.service import TodoService
from todo.models import Task


def test_add_task_success():
    """Test adding a task successfully."""
    service = TodoService()

    task = service.add_task("Test task")

    assert task.id == 1
    assert task.title == "Test task"
    assert task.completed is False


def test_add_task_empty_title():
    """Test adding a task with empty title raises ValueError."""
    service = TodoService()

    with pytest.raises(ValueError, match="Task title cannot be empty"):
        service.add_task("")


def test_add_task_whitespace_only_title():
    """Test adding a task with whitespace-only title raises ValueError."""
    service = TodoService()

    with pytest.raises(ValueError, match="Task title cannot be empty"):
        service.add_task("   ")


def test_add_task_strips_whitespace():
    """Test adding a task strips leading/trailing whitespace."""
    service = TodoService()

    task = service.add_task("  Test task  ")

    assert task.title == "Test task"


def test_get_all_tasks_empty():
    """Test getting all tasks when none exist."""
    service = TodoService()

    tasks = service.get_all_tasks()

    assert tasks == []


def test_get_all_tasks_with_tasks():
    """Test getting all tasks when they exist."""
    service = TodoService()
    service.add_task("First task")
    service.add_task("Second task")

    tasks = service.get_all_tasks()

    assert len(tasks) == 2
    assert tasks[0].title == "First task"
    assert tasks[1].title == "Second task"


def test_update_task_success():
    """Test updating a task successfully."""
    service = TodoService()
    original_task = service.add_task("Original task")

    updated_task = service.update_task(original_task.id, "Updated task")

    assert updated_task.id == 1
    assert updated_task.title == "Updated task"


def test_update_task_empty_title():
    """Test updating a task with empty title raises ValueError."""
    service = TodoService()
    task = service.add_task("Original task")

    with pytest.raises(ValueError, match="Task title cannot be empty"):
        service.update_task(task.id, "")


def test_update_task_not_found():
    """Test updating a non-existent task raises ValueError."""
    service = TodoService()
    service.add_task("Test task")

    with pytest.raises(ValueError, match="Task with ID 999 not found"):
        service.update_task(999, "Updated task")


def test_delete_task_success():
    """Test deleting a task successfully."""
    service = TodoService()
    task1 = service.add_task("First task")
    task2 = service.add_task("Second task")

    result = service.delete_task(task1.id)

    assert result is True
    tasks = service.get_all_tasks()
    assert len(tasks) == 1
    assert tasks[0].id == 2


def test_delete_task_not_found():
    """Test deleting a non-existent task raises ValueError."""
    service = TodoService()
    service.add_task("Test task")

    with pytest.raises(ValueError, match="Task with ID 999 not found"):
        service.delete_task(999)


def test_add_task_with_special_characters():
    """Test adding a task with special characters in the title."""
    service = TodoService()

    task = service.add_task("Test task with special chars: !@#$%^&*()")

    assert task.title == "Test task with special chars: !@#$%^&*()"


def test_mark_task_complete_success():
    """Test marking a task as complete successfully."""
    service = TodoService()
    task = service.add_task("Test task")

    completed_task = service.mark_task_complete(task.id)

    assert completed_task.completed is True


def test_mark_task_complete_not_found():
    """Test marking a non-existent task as complete raises ValueError."""
    service = TodoService()
    service.add_task("Test task")

    with pytest.raises(ValueError, match="Task with ID 999 not found"):
        service.mark_task_complete(999)