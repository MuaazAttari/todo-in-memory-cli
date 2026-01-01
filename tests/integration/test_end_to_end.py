"""
Integration tests for the Todo application end-to-end functionality.
"""

import io
import sys
from contextlib import redirect_stdout
import pytest
from todo.cli import TodoCLI
from todo.service import TodoService
from todo.models import InMemoryTaskStorage


def test_cli_add_task():
    """Test adding a task via CLI."""
    storage = InMemoryTaskStorage()
    service = TodoService(storage)
    cli = TodoCLI(service)

    # Capture stdout to verify the output
    captured_output = io.StringIO()
    with redirect_stdout(captured_output):
        cli.add_task("Test task")

    output = captured_output.getvalue().strip()
    assert output == "Task added with ID: 1"


def test_cli_add_task_empty():
    """Test adding an empty task via CLI shows error."""
    storage = InMemoryTaskStorage()
    service = TodoService(storage)
    cli = TodoCLI(service)

    captured_output = io.StringIO()
    with redirect_stdout(captured_output):
        cli.add_task("")

    output = captured_output.getvalue().strip()
    assert output == "Error: Task title cannot be empty"


def test_cli_list_tasks_empty():
    """Test listing tasks when none exist."""
    storage = InMemoryTaskStorage()
    service = TodoService(storage)
    cli = TodoCLI(service)

    captured_output = io.StringIO()
    with redirect_stdout(captured_output):
        cli.list_tasks()

    output = captured_output.getvalue().strip()
    assert output == "No tasks found."


def test_cli_list_tasks_with_tasks():
    """Test listing tasks when they exist."""
    storage = InMemoryTaskStorage()
    service = TodoService(storage)
    cli = TodoCLI(service)

    # Add some tasks first
    service.add_task("First task")
    service.add_task("Second task")

    captured_output = io.StringIO()
    with redirect_stdout(captured_output):
        cli.list_tasks()

    output = captured_output.getvalue().strip()
    lines = output.split('\n')
    assert "ID\tTitle\tStatus" in output
    assert "1\tFirst task\t○" in output
    assert "2\tSecond task\t○" in output


def test_cli_update_task():
    """Test updating a task via CLI."""
    storage = InMemoryTaskStorage()
    service = TodoService(storage)
    cli = TodoCLI(service)

    # Add a task first
    task = service.add_task("Original task")

    captured_output = io.StringIO()
    with redirect_stdout(captured_output):
        cli.update_task(task.id, "Updated task")

    output = captured_output.getvalue().strip()
    assert output == f"Task {task.id} updated successfully"


def test_cli_delete_task():
    """Test deleting a task via CLI."""
    storage = InMemoryTaskStorage()
    service = TodoService(storage)
    cli = TodoCLI(service)

    # Add a task first
    task = service.add_task("Test task")

    captured_output = io.StringIO()
    with redirect_stdout(captured_output):
        cli.delete_task(task.id)

    output = captured_output.getvalue().strip()
    assert output == f"Task {task.id} deleted successfully"


def test_cli_complete_task():
    """Test marking a task as complete via CLI."""
    storage = InMemoryTaskStorage()
    service = TodoService(storage)
    cli = TodoCLI(service)

    # Add a task first
    task = service.add_task("Test task")

    captured_output = io.StringIO()
    with redirect_stdout(captured_output):
        cli.complete_task(task.id)

    output = captured_output.getvalue().strip()
    assert output == f"Task {task.id} marked as complete"


def test_cli_complete_task_then_list():
    """Test marking a task as complete and then listing shows completion status."""
    storage = InMemoryTaskStorage()
    service = TodoService(storage)
    cli = TodoCLI(service)

    # Add a task first
    task = service.add_task("Test task")

    # Mark as complete
    captured_output = io.StringIO()
    with redirect_stdout(captured_output):
        cli.complete_task(task.id)
    # Clear the output buffer
    captured_output = io.StringIO()

    # List tasks to see the completion status
    with redirect_stdout(captured_output):
        cli.list_tasks()

    output = captured_output.getvalue().strip()
    assert "1\tTest task\t✓" in output