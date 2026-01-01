# Data Model: Todo In-Memory Python Console App

## Task Entity

### Fields
- **id**: Integer or String (unique identifier for each task)
- **title**: String (the task description/text)
- **completed**: Boolean (completion status - true for completed, false for incomplete)

### Validation Rules
- **id**: Must be unique across all tasks
- **title**: Must be a non-empty string
- **completed**: Must be a boolean value (defaults to False when creating new tasks)

### State Transitions
- **Creation**: New tasks are created with `completed=False`
- **Update**: Task title can be changed while preserving the id
- **Completion**: Task status can be updated from `False` to `True`
- **Deletion**: Task is removed from the in-memory collection

## In-Memory Storage

### Collection Type
- **tasks**: A dictionary or list to store Task entities in memory
- If dictionary: keys are task IDs, values are Task objects
- If list: each item is a Task object with unique ID field

### Operations
- **Create**: Add new Task to collection with unique ID
- **Read**: Retrieve Task by ID or get all Tasks
- **Update**: Modify existing Task's title or completion status
- **Delete**: Remove Task from collection by ID