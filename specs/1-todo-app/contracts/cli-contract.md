# CLI Contract: Todo In-Memory Python Console App

## Command Structure
```
python main.py <command> [arguments]
```

## Commands

### Add Task
**Command**: `add`
**Arguments**:
- `title` (string, required): The task description

**Example**:
```
python main.py add "Buy groceries"
```

**Response**:
- Success: "Task added with ID: X"
- Error: Error message to stderr

### List Tasks
**Command**: `list`
**Arguments**: None

**Example**:
```
python main.py list
```

**Response**:
- Success: Formatted list of all tasks with ID, title, and completion status
- Error: Error message to stderr

### Update Task
**Command**: `update`
**Arguments**:
- `id` (integer, required): The task ID
- `title` (string, required): The new task description

**Example**:
```
python main.py update 1 "Updated task description"
```

**Response**:
- Success: "Task X updated successfully"
- Error: Error message to stderr

### Delete Task
**Command**: `delete`
**Arguments**:
- `id` (integer, required): The task ID

**Example**:
```
python main.py delete 1
```

**Response**:
- Success: "Task X deleted successfully"
- Error: Error message to stderr

### Complete Task
**Command**: `complete`
**Arguments**:
- `id` (integer, required): The task ID

**Example**:
```
python main.py complete 1
```

**Response**:
- Success: "Task X marked as complete"
- Error: Error message to stderr