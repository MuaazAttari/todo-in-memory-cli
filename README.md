# Todo In-Memory Python Console App

A command-line Todo application that manages tasks entirely in memory. This application provides basic CRUD-style operations on tasks with all data stored only in memory and no persistence.

## Features

- Add new tasks
- View all tasks
- Update existing tasks
- Delete tasks
- Mark tasks as complete

## Prerequisites

- Python 3.13 or higher
- UV package manager (optional, for environment management)

## Setup

1. Clone the repository
2. Navigate to the project directory
3. Install dependencies (if any): `pip install -e .` or `uv pip install -e .`

## Usage

The application supports the following commands:

### Add a Task
```bash
python src/main.py add "Task description here"
```

### List All Tasks
```bash
python src/main.py list
```

### Update a Task
```bash
python src/main.py update <task_id> "New task description"
```

### Delete a Task
```bash
python src/main.py delete <task_id>
```

### Mark Task as Complete
```bash
python src/main.py complete <task_id>
```

## Example Workflow
1. Add a task: `python src/main.py add "Buy groceries"`
2. List tasks: `python src/main.py list`
3. Mark as complete: `python src/main.py complete 1`
4. Update task: `python src/main.py update 1 "Buy groceries - done"`
5. Delete task: `python src/main.py delete 1`

## Interactive Mode
The application also supports an interactive mode with a menu-driven interface. To start interactive mode, run the application without any arguments:

```bash
python src/main.py
```

In interactive mode, you can:
- Add tasks using the menu
- View all tasks with their status
- Update existing tasks
- Delete tasks
- Mark tasks as complete
- Exit the application

## Notes
- All data is stored in memory only and will be lost when the application exits
- Task IDs are automatically assigned when tasks are created
- The application is stateless between command executions (each command runs in a separate process)
- The application provides clear error messages for invalid inputs