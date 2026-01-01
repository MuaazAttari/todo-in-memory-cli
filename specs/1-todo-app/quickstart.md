# Quickstart Guide: Todo In-Memory Python Console App

## Prerequisites
- Python 3.13 or higher
- UV package manager

## Setup
1. Clone the repository
2. Navigate to the project directory
3. Install dependencies: `uv sync` (or `pip install -r requirements.txt`)

## Running the Application
Execute the main application file:
```bash
python src/main.py
```

## Basic Usage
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

## Notes
- All data is stored in memory only and will be lost when the application exits
- Task IDs are automatically assigned when tasks are created
- The application provides clear error messages for invalid inputs