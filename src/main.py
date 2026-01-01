"""
Entry point for the Todo In-Memory Python Console App.
"""

import argparse
from todo.cli import TodoCLI


def create_parser() -> argparse.ArgumentParser:
    """
    Create and configure the argument parser.

    Returns:
        Configured ArgumentParser instance
    """
    parser = argparse.ArgumentParser(
        description="Todo In-Memory Python Console App",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s add "Buy groceries"
  %(prog)s list
  %(prog)s update 1 "Buy groceries - done"
  %(prog)s delete 1
  %(prog)s complete 1
        """
    )
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Add command
    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("title", help="Task title")

    # List command
    list_parser = subparsers.add_parser("list", help="List all tasks")

    # Update command
    update_parser = subparsers.add_parser("update", help="Update a task")
    update_parser.add_argument("task_id", type=int, help="Task ID")
    update_parser.add_argument("title", help="New task title")

    # Delete command
    delete_parser = subparsers.add_parser("delete", help="Delete a task")
    delete_parser.add_argument("task_id", type=int, help="Task ID")

    # Complete command
    complete_parser = subparsers.add_parser("complete", help="Mark a task as complete")
    complete_parser.add_argument("task_id", type=int, help="Task ID")

    return parser


def main() -> None:
    """
    Main entry point for the application.
    """
    parser = create_parser()
    args = parser.parse_args()

    cli = TodoCLI()

    # If no command is provided, start interactive mode
    if not args.command:
        print("Starting interactive mode...")
        cli.run_interactive()
    else:
        cli.run(args)


if __name__ == "__main__":
    main()