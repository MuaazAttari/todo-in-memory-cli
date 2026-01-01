# Quickstart Guide: Interactive CLI Mode for Todo App

## Prerequisites
- Python 3.13 or higher
- UV package manager

## Setup
1. Clone the repository
2. Navigate to the project directory
3. Install dependencies: `uv sync` (or `pip install -e .`)

## Running the Application in Interactive Mode
Execute the main application file without arguments to start in interactive mode:
```bash
python src/main.py
```

## Interactive Mode Usage
When running in interactive mode, the application will display a menu with the following options:

### Menu Options
1. 📝 Add Task - Add a new task to the list
2. 📋 View All Tasks - Display all tasks with their status
3. ✏️ Update Task - Modify an existing task's title
4. 🗑️ Delete Task - Remove a task from the list
5. ✅ Mark Task Complete - Mark a task as completed
6. 🚪 Exit - Quit the application

### Navigation
- Enter the number corresponding to your desired action
- Follow the contextual prompts for required information
- After each action, the menu will be displayed again
- Enter 6 to exit the interactive mode

## Example Interactive Session
```
Todo App - Interactive Mode
===========================
1. 📝 Add Task
2. 📋 View All Tasks
3. ✏️ Update Task
4. 🗑️ Delete Task
5. ✅ Mark Task Complete
6. 🚪 Exit

Select an option (1-6): 1
Enter task title: Buy groceries
Task added with ID: 1

Todo App - Interactive Mode
===========================
1. 📝 Add Task
2. 📋 View All Tasks
3. ✏️ Update Task
4. 🗑️ Delete Task
5. ✅ Mark Task Complete
6. 🚪 Exit

Select an option (1-6): 2
ID    Title           Status
--    -----           ------
1     Buy groceries   ○

Todo App - Interactive Mode
===========================
1. 📝 Add Task
2. 📋 View All Tasks
3. ✏️ Update Task
4. 🗑️ Delete Task
5. ✅ Mark Task Complete
6. 🚪 Exit

Select an option (1-6): 6
Goodbye!
```

## Notes
- All data is stored in memory only and will be lost when the application exits
- The interactive mode maintains the same in-memory constraints as the command-line mode
- Invalid menu selections will be handled gracefully with error messages
- The application remains responsive after invalid input