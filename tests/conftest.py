"""
Test configuration and fixtures for the Todo application.
"""

import pytest
from todo.models import InMemoryTaskStorage
from todo.service import TodoService


@pytest.fixture
def storage():
    """Create a fresh InMemoryTaskStorage instance for each test."""
    return InMemoryTaskStorage()


@pytest.fixture
def service():
    """Create a fresh TodoService instance for each test."""
    return TodoService()


@pytest.fixture
def service_with_tasks():
    """Create a TodoService instance with some pre-existing tasks."""
    service = TodoService()
    service.add_task("Task 1")
    service.add_task("Task 2")
    service.add_task("Task 3")
    return service