"""
Command-line interface for the Todo application.
"""

import argparse
from typing import List, Dict
from .service import TodoService
from .models import Task


class TodoCLI:
    """
    Command-line interface for the Todo application.
    """
    def __init__(self, service: TodoService = None):
        self.service = service or TodoService()

    def add_task(self, title: str) -> None:
        """
        Add a new task.

        Args:
            title: The task description
        """
        try:
            task = self.service.add_task(title)
            print(f"Task added with ID: {task.id}")
        except ValueError as e:
            print(f"Error: {e}")

    def list_tasks(self) -> None:
        """
        List all tasks with their ID, title, and completion status.
        """
        tasks = self.service.get_all_tasks()

        if not tasks:
            print("No tasks found.")
            return

        print("ID\tTitle\tStatus")
        print("--\t-----\t------")
        for task in tasks:
            status = "✓" if task.completed else "○"
            print(f"{task.id}\t{task.title}\t{status}")

    def update_task(self, task_id: int, title: str) -> None:
        """
        Update an existing task's title.

        Args:
            task_id: The ID of the task to update
            title: The new title for the task
        """
        try:
            task = self.service.update_task(task_id, title)
            print(f"Task {task.id} updated successfully")
        except ValueError as e:
            print(f"Error: {e}")

    def delete_task(self, task_id: int) -> None:
        """
        Delete a task by its ID.

        Args:
            task_id: The ID of the task to delete
        """
        try:
            deleted = self.service.delete_task(task_id)
            if deleted:
                print(f"Task {task_id} deleted successfully")
            else:
                print(f"Task {task_id} not found")
        except ValueError as e:
            print(f"Error: {e}")

    def complete_task(self, task_id: int) -> None:
        """
        Mark a task as complete.

        Args:
            task_id: The ID of the task to mark as complete
        """
        try:
            task = self.service.mark_task_complete(task_id)
            print(f"Task {task.id} marked as complete")
        except ValueError as e:
            print(f"Error: {e}")

    def _display_menu(self) -> None:
        """
        Display the interactive menu with emoji-enhanced labels.
        """
        import sys
        import os

        # Check if the system can handle emojis properly
        try:
            # Test if we can output an emoji
            test_emoji = "📝"
            test_emoji.encode(sys.stdout.encoding or 'utf-8')
            # If no exception, emojis are supported
            menu_items = [
                "1. 📝 Add Task",
                "2. 📋 View All Tasks",
                "3. ✏️  Update Task",
                "4. 🗑️  Delete Task",
                "5. ✅ Mark Task Complete",
                "6. 🚪 Exit"
            ]
        except UnicodeEncodeError:
            # If there's an encoding error, use fallback text
            menu_items = [
                "1. [+] Add Task",
                "2. [V] View All Tasks",
                "3. [E] Edit Task",
                "4. [X] Delete Task",
                "5. [C] Mark Complete",
                "6. [Q] Exit"
            ]

        print("\nTodo App - Interactive Mode")
        print("===========================")
        for item in menu_items:
            print(item)
        print()

    def _get_user_input(self, prompt: str) -> str:
        """
        Get user input with a given prompt.

        Args:
            prompt: The prompt to display to the user

        Returns:
            The user's input as a string
        """
        return input(prompt).strip()

    def _get_menu_selection(self) -> int:
        """
        Get and validate menu selection from user.

        Returns:
            The validated menu selection as an integer
        """
        while True:
            try:
                selection = self._get_user_input("Select an option (1-6): ")
                if not selection:
                    print("Please enter a number between 1 and 6.")
                    continue
                num = int(selection)
                if 1 <= num <= 6:
                    return num
                else:
                    print("Please enter a number between 1 and 6.")
            except ValueError:
                print("Please enter a valid number between 1 and 6.")

    def _interactive_add_task(self) -> None:
        """
        Interactive method for adding a task.
        """
        title = self._get_user_input("Enter task title: ")
        if not title:
            print("Task title cannot be empty.")
            return
        self.add_task(title)

    def _interactive_update_task(self) -> None:
        """
        Interactive method for updating a task.
        """
        try:
            task_id_input = self._get_user_input("Enter task ID to update: ")
            if not task_id_input:
                print("Task ID cannot be empty.")
                return
            task_id = int(task_id_input)
            new_title = self._get_user_input(f"Enter new title for task {task_id}: ")
            if not new_title:
                print("New title cannot be empty.")
                return
            self.update_task(task_id, new_title)
        except ValueError:
            print("Please enter a valid task ID (number).")

    def _interactive_delete_task(self) -> None:
        """
        Interactive method for deleting a task.
        """
        try:
            task_id_input = self._get_user_input("Enter task ID to delete: ")
            if not task_id_input:
                print("Task ID cannot be empty.")
                return
            task_id = int(task_id_input)
            self.delete_task(task_id)
        except ValueError:
            print("Please enter a valid task ID (number).")

    def _interactive_complete_task(self) -> None:
        """
        Interactive method for marking a task as complete.
        """
        try:
            task_id_input = self._get_user_input("Enter task ID to mark complete: ")
            if not task_id_input:
                print("Task ID cannot be empty.")
                return
            task_id = int(task_id_input)
            self.complete_task(task_id)
        except ValueError:
            print("Please enter a valid task ID (number).")

    def run_interactive(self) -> None:
        """
        Run the interactive menu loop.
        """
        while True:
            self._display_menu()
            selection = self._get_menu_selection()

            if selection == 1:
                self._interactive_add_task()
            elif selection == 2:
                self.list_tasks()  # Reuse existing method
            elif selection == 3:
                self._interactive_update_task()
            elif selection == 4:
                self._interactive_delete_task()
            elif selection == 5:
                self._interactive_complete_task()
            elif selection == 6:
                print("Goodbye!")
                break

            # Pause to let user see the result before showing menu again
            try:
                input("\nPress Enter to continue...")
            except EOFError:
                # Handle case where input is not available (e.g., automated testing)
                print("\nContinuing...")

    def run(self, args: argparse.Namespace) -> None:
        """
        Execute the appropriate command based on parsed arguments.

        Args:
            args: Parsed command-line arguments
        """
        if args.command == "add":
            self.add_task(args.title)
        elif args.command == "list":
            self.list_tasks()
        elif args.command == "update":
            self.update_task(args.task_id, args.title)
        elif args.command == "delete":
            self.delete_task(args.task_id)
        elif args.command == "complete":
            self.complete_task(args.task_id)
        else:
            print("Invalid command")