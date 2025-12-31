"""
CLI interface and command parsing for the todo application.
"""
import argparse
import sys
from typing import Optional
from src.services.todo_service import TodoService
from src.lib.storage import PersistentStorage


class TodoCLI:
    """
    Command-line interface for the todo application.
    Handles all user commands and provides appropriate feedback.
    """

    def __init__(self):
        """Initialize the CLI with storage and service."""
        self.storage = PersistentStorage()
        self.service = TodoService(self.storage)

    def run(self, args: Optional[list] = None):
        """
        Run the CLI application with the provided arguments.

        Args:
            args: Command line arguments (for testing), or None to use sys.argv
        """
        parser = argparse.ArgumentParser(
            prog='todo',
            description='A simple todo application',
            epilog='Use "todo <command> --help" for more information about a command.'
        )

        # Add subparsers for different commands
        subparsers = parser.add_subparsers(dest='command', help='Available commands')

        # Add command
        add_parser = subparsers.add_parser('add', help='Add a new todo task')
        add_parser.add_argument('description', nargs='*', help='Description of the task')
        add_parser.add_argument('--priority', '-p', choices=['high', 'medium', 'low'],
                                default='medium', help='Priority level (high, medium, low)')
        add_parser.add_argument('--tag', '-t', action='append', help='Tags for the task (can be used multiple times)')
        add_parser.add_argument('--due-date', help='Due date in ISO format (YYYY-MM-DD or YYYY-MM-DDTHH:MM:SS)')
        add_parser.add_argument('--recurring', '-r', choices=['daily', 'weekly', 'monthly', 'yearly'],
                                help='Recurring pattern for the task')
        add_parser.add_argument('--reminder', help='Reminder time in ISO format (YYYY-MM-DDTHH:MM:SS)')

        # List command
        list_parser = subparsers.add_parser('list', help='List all todo tasks')
        list_parser.add_argument('--sort', '-s', choices=['priority', 'description', 'due_date'],
                                 help='Sort tasks by specified criteria')
        list_parser.add_argument('--reverse', action='store_true', help='Reverse sort order')
        list_parser.add_argument('--due', choices=['all', 'today', 'week', 'overdue'], default='all',
                                 help='Filter by due date (all, today, week, overdue)')

        # Search command
        search_parser = subparsers.add_parser('search', help='Search tasks by keyword')
        search_parser.add_argument('keyword', help='Keyword to search for')
        search_parser.add_argument('--sort', '-s', choices=['priority', 'description', 'due_date'],
                                   help='Sort results by specified criteria')
        search_parser.add_argument('--reverse', action='store_true', help='Reverse sort order')

        # Filter command
        filter_parser = subparsers.add_parser('filter', help='Filter tasks by criteria')
        filter_parser.add_argument('--status', choices=['pending', 'completed'], help='Filter by status')
        filter_parser.add_argument('--priority', choices=['high', 'medium', 'low'], help='Filter by priority')
        filter_parser.add_argument('--tag', help='Filter by tag')
        filter_parser.add_argument('--sort', '-s', choices=['priority', 'description', 'due_date'],
                                   help='Sort results by specified criteria')
        filter_parser.add_argument('--reverse', action='store_true', help='Reverse sort order')

        # Priority command
        priority_parser = subparsers.add_parser('priority', help='Update task priority')
        priority_parser.add_argument('task_id', help='ID of the task to update')
        priority_parser.add_argument('priority', choices=['high', 'medium', 'low'], help='New priority level')

        # Tag command
        tag_parser = subparsers.add_parser('tag', help='Manage task tags')
        tag_parser.add_argument('task_id', help='ID of the task to update')
        tag_parser.add_argument('action', choices=['add', 'remove'], help='Action to perform')
        tag_parser.add_argument('tag', help='Tag to add or remove')

        # Complete command
        complete_parser = subparsers.add_parser('complete', help='Mark a task as complete')
        complete_parser.add_argument('task_id', nargs='?', help='ID of the task to complete')

        # Update command
        update_parser = subparsers.add_parser('update', help='Update a task description')
        update_parser.add_argument('task_id', nargs='?', help='ID of the task to update')
        update_parser.add_argument('new_description', nargs='*', help='New description for the task')

        # Delete command
        delete_parser = subparsers.add_parser('delete', help='Delete a task')
        delete_parser.add_argument('task_id', nargs='?', help='ID of the task to delete')

        # Recurring command
        recurring_parser = subparsers.add_parser('recurring', help='Manage recurring tasks')
        recurring_parser.add_argument('task_id', help='ID of the task to update')
        recurring_parser.add_argument('pattern', choices=['daily', 'weekly', 'monthly', 'yearly', 'none'],
                                      help='Recurring pattern (use "none" to disable)')

        # Due date command
        due_parser = subparsers.add_parser('due', help='Set due date for a task')
        due_parser.add_argument('task_id', help='ID of the task to update')
        due_parser.add_argument('date', help='Due date in ISO format (YYYY-MM-DD or YYYY-MM-DDTHH:MM:SS)')

        # Reminder command
        reminder_parser = subparsers.add_parser('reminder', help='Set reminder for a task')
        reminder_parser.add_argument('task_id', help='ID of the task to update')
        reminder_parser.add_argument('time', help='Reminder time in ISO format (YYYY-MM-DDTHH:MM:SS)')

        # Upcoming command
        upcoming_parser = subparsers.add_parser('upcoming', help='Show upcoming tasks')
        upcoming_parser.add_argument('--days', type=int, default=7, help='Number of days to look ahead (default: 7)')

        # Overdue command
        overdue_parser = subparsers.add_parser('overdue', help='Show overdue tasks')

        # Version command
        parser.add_argument(
            '-v', '--version',
            action='version',
            version='%(prog)s 1.0.0',
            help='Show program version'
        )

        # Interactive command
        interactive_parser = subparsers.add_parser('interactive', help='Interactive mode for step-by-step task creation')
        create_parser = subparsers.add_parser('create', help='Create a task with interactive step-by-step process')

        # Add exit command option
        exit_parser = subparsers.add_parser('exit', help='Exit the application')
        help_parser = subparsers.add_parser('help', help='Show help information')

        # Parse arguments
        parsed_args = parser.parse_args(args)

        # Handle commands
        try:
            if parsed_args.command == 'add':
                self._handle_add(parsed_args)
            elif parsed_args.command == 'create':
                self._handle_interactive(parsed_args)
            elif parsed_args.command == 'interactive':
                self._handle_interactive(parsed_args)
            elif parsed_args.command == 'list':
                self._handle_list(parsed_args)
            elif parsed_args.command == 'search':
                self._handle_search(parsed_args)
            elif parsed_args.command == 'filter':
                self._handle_filter(parsed_args)
            elif parsed_args.command == 'priority':
                self._handle_priority(parsed_args)
            elif parsed_args.command == 'tag':
                self._handle_tag(parsed_args)
            elif parsed_args.command == 'complete':
                self._handle_complete(parsed_args)
            elif parsed_args.command == 'update':
                self._handle_update(parsed_args)
            elif parsed_args.command == 'delete':
                self._handle_delete(parsed_args)
            elif parsed_args.command == 'recurring':
                self._handle_recurring(parsed_args)
            elif parsed_args.command == 'due':
                self._handle_due(parsed_args)
            elif parsed_args.command == 'reminder':
                self._handle_reminder(parsed_args)
            elif parsed_args.command == 'upcoming':
                self._handle_upcoming(parsed_args)
            elif parsed_args.command == 'overdue':
                self._handle_overdue(parsed_args)
            elif parsed_args.command == 'exit':
                print("Exiting todo application. Goodbye!")
                sys.exit(0)
            elif parsed_args.command == 'help' or parsed_args.command is None:
                # No command provided, show help
                parser.print_help()
            else:
                # No command provided, show help
                parser.print_help()
        except KeyboardInterrupt:
            print("\nOperation cancelled by user.", file=sys.stderr)
            sys.exit(1)
        except Exception as e:
            self._handle_error(e)

    def _handle_add(self, args):
        """Handle the add command."""
        # If no description is provided, switch to interactive mode
        if not args.description:
            self._handle_interactive(args)
        else:
            # Process the command-line provided arguments
            description = ' '.join(args.description)
            try:
                task = self.service.add_task(
                    description=description,
                    priority=args.priority,
                    tags=args.tag,
                    due_date=args.due_date,
                    recurring_pattern=args.recurring,
                    reminder_time=args.reminder
                )
                print(f"Task added successfully with ID: {task.id}")
                if args.due_date:
                    print(f"  Due date: {args.due_date}")
                if args.recurring:
                    print(f"  Recurring: {args.recurring}")
                if args.reminder:
                    print(f"  Reminder: {args.reminder}")
            except ValueError as e:
                print(f"Error: {str(e)}", file=sys.stderr)
                sys.exit(1)

    def _handle_list(self, args):
        """Handle the list command."""
        tasks = self.service.list_tasks()

        # Apply due date filtering
        if args.due == 'today':
            from datetime import datetime
            today = datetime.now().date().isoformat()
            tasks = [t for t in tasks if t.due_date and t.due_date.startswith(today) and t.status == 'pending']
        elif args.due == 'week':
            tasks = self.service.get_tasks_due_soon(7)
        elif args.due == 'overdue':
            tasks = self.service.get_overdue_tasks()
        # 'all' shows all tasks (default behavior)

        # Apply sorting if specified
        if args.sort:
            tasks = self.service.sort_tasks(args.sort, args.reverse)

        if not tasks:
            print("No tasks found.")
            return

        # Enhanced table format with more columns
        print(f"{'ID':<3} {'Status':<8} {'Priority':<8} {'Due Date':<12} {'Recurring':<10} {'Reminder':<12} {'Tags':<15} {'Description':<25}")
        print("-" * 110)

        for task in tasks:
            status = "✓" if task.status == "completed" else "○"
            due_date_str = task.due_date[:10] if task.due_date else ""
            recurring_str = task.recurring_pattern if task.recurring_pattern else ""
            reminder_str = task.reminder_time[:10] if task.reminder_time else ""
            tags_str = ",".join(task.tags) if task.tags else ""
            # Truncate description if too long
            desc = task.description[:22] + "..." if len(task.description) > 25 else task.description
            print(f"{task.id:<3} {status:<8} {task.priority:<8} {due_date_str:<12} {recurring_str:<10} {reminder_str:<12} {tags_str:<15} {desc:<25}")

    def _handle_search(self, args):
        """Handle the search command."""
        tasks = self.service.search_tasks(args.keyword)

        # Apply sorting if specified
        if args.sort:
            tasks = self.service.sort_tasks(args.sort, args.reverse)

        if not tasks:
            print(f"No tasks found matching '{args.keyword}'.")
            return

        print(f"Search results for '{args.keyword}':")
        # Enhanced table format with more columns
        print(f"{'ID':<3} {'Status':<8} {'Priority':<8} {'Due Date':<12} {'Recurring':<10} {'Reminder':<12} {'Tags':<15} {'Description':<25}")
        print("-" * 110)

        for task in tasks:
            status = "✓" if task.status == "completed" else "○"
            due_date_str = task.due_date[:10] if task.due_date else ""
            recurring_str = task.recurring_pattern if task.recurring_pattern else ""
            reminder_str = task.reminder_time[:10] if task.reminder_time else ""
            tags_str = ",".join(task.tags) if task.tags else ""
            # Truncate description if too long
            desc = task.description[:22] + "..." if len(task.description) > 25 else task.description
            print(f"{task.id:<3} {status:<8} {task.priority:<8} {due_date_str:<12} {recurring_str:<10} {reminder_str:<12} {tags_str:<15} {desc:<25}")

    def _handle_filter(self, args):
        """Handle the filter command."""
        tasks = self.service.filter_tasks(
            status=args.status,
            priority=args.priority,
            tag=args.tag
        )

        # Apply sorting if specified
        if args.sort:
            tasks = self.service.sort_tasks(args.sort, args.reverse)

        if not tasks:
            print("No tasks found matching the filter criteria.")
            return

        print("Filtered tasks:")
        # Enhanced table format with more columns
        print(f"{'ID':<3} {'Status':<8} {'Priority':<8} {'Due Date':<12} {'Recurring':<10} {'Reminder':<12} {'Tags':<15} {'Description':<25}")
        print("-" * 110)

        for task in tasks:
            status = "✓" if task.status == "completed" else "○"
            due_date_str = task.due_date[:10] if task.due_date else ""
            recurring_str = task.recurring_pattern if task.recurring_pattern else ""
            reminder_str = task.reminder_time[:10] if task.reminder_time else ""
            tags_str = ",".join(task.tags) if task.tags else ""
            # Truncate description if too long
            desc = task.description[:22] + "..." if len(task.description) > 25 else task.description
            print(f"{task.id:<3} {status:<8} {task.priority:<8} {due_date_str:<12} {recurring_str:<10} {reminder_str:<12} {tags_str:<15} {desc:<25}")

    def _handle_priority(self, args):
        """Handle the priority command."""
        try:
            task_id = int(args.task_id)
        except ValueError:
            print(f"Error: Task ID must be a number, got '{args.task_id}'", file=sys.stderr)
            sys.exit(1)

        success = self.service.update_task_priority(task_id, args.priority)
        if success:
            print(f"Task {task_id} priority updated to {args.priority}")
        else:
            print(f"Error: Task with ID {task_id} not found", file=sys.stderr)
            sys.exit(1)

    def _handle_tag(self, args):
        """Handle the tag command."""
        try:
            task_id = int(args.task_id)
        except ValueError:
            print(f"Error: Task ID must be a number, got '{args.task_id}'", file=sys.stderr)
            sys.exit(1)

        if args.action == 'add':
            success = self.service.add_task_tag(task_id, args.tag)
            if success:
                print(f"Tag '{args.tag}' added to task {task_id}")
            else:
                print(f"Error: Task with ID {task_id} not found", file=sys.stderr)
                sys.exit(1)
        elif args.action == 'remove':
            success = self.service.remove_task_tag(task_id, args.tag)
            if success:
                print(f"Tag '{args.tag}' removed from task {task_id}")
            else:
                print(f"Error: Task with ID {task_id} not found", file=sys.stderr)
                sys.exit(1)

    def _handle_complete(self, args):
        """Handle the complete command."""
        if not args.task_id:
            print("Error: Please provide a task ID", file=sys.stderr)
            print("Usage: todo complete <task_id>", file=sys.stderr)
            sys.exit(1)

        try:
            task_id = int(args.task_id)
        except ValueError:
            print(f"Error: Task ID must be a number, got '{args.task_id}'", file=sys.stderr)
            sys.exit(1)

        success = self.service.complete_task(task_id)
        if success:
            print(f"Task {task_id} marked as completed")
        else:
            print(f"Error: Task with ID {task_id} not found", file=sys.stderr)
            sys.exit(1)

    def _handle_update(self, args):
        """Handle the update command."""
        if not args.task_id:
            print("Error: Please provide a task ID", file=sys.stderr)
            print("Usage: todo update <task_id> \"new description\"", file=sys.stderr)
            sys.exit(1)

        if not args.new_description:
            print("Error: Please provide a new description", file=sys.stderr)
            print("Usage: todo update <task_id> \"new description\"", file=sys.stderr)
            sys.exit(1)

        try:
            task_id = int(args.task_id)
        except ValueError:
            print(f"Error: Task ID must be a number, got '{args.task_id}'", file=sys.stderr)
            sys.exit(1)

        new_description = ' '.join(args.new_description)
        success = self.service.update_task(task_id, new_description)
        if success:
            print(f"Task {task_id} updated successfully")
        else:
            print(f"Error: Task with ID {task_id} not found", file=sys.stderr)
            sys.exit(1)

    def _handle_delete(self, args):
        """Handle the delete command."""
        if not args.task_id:
            print("Error: Please provide a task ID", file=sys.stderr)
            print("Usage: todo delete <task_id>", file=sys.stderr)
            sys.exit(1)

        try:
            task_id = int(args.task_id)
        except ValueError:
            print(f"Error: Task ID must be a number, got '{args.task_id}'", file=sys.stderr)
            sys.exit(1)

        success = self.service.delete_task(task_id)
        if success:
            print(f"Task {task_id} deleted successfully")
        else:
            print(f"Error: Task with ID {task_id} not found", file=sys.stderr)
            sys.exit(1)

    def _handle_recurring(self, args):
        """Handle the recurring command."""
        try:
            task_id = int(args.task_id)
        except ValueError:
            print(f"Error: Task ID must be a number, got '{args.task_id}'", file=sys.stderr)
            sys.exit(1)

        success = self.service.set_recurring_pattern(task_id, args.pattern)
        if success:
            print(f"Task {task_id} recurring pattern set to {args.pattern}")
        else:
            print(f"Error: Task with ID {task_id} not found", file=sys.stderr)
            sys.exit(1)

    def _handle_due(self, args):
        """Handle the due date command."""
        try:
            task_id = int(args.task_id)
        except ValueError:
            print(f"Error: Task ID must be a number, got '{args.task_id}'", file=sys.stderr)
            sys.exit(1)

        success = self.service.set_due_date(task_id, args.date)
        if success:
            print(f"Task {task_id} due date set to {args.date}")
        else:
            print(f"Error: Task with ID {task_id} not found", file=sys.stderr)
            sys.exit(1)

    def _handle_reminder(self, args):
        """Handle the reminder command."""
        try:
            task_id = int(args.task_id)
        except ValueError:
            print(f"Error: Task ID must be a number, got '{args.task_id}'", file=sys.stderr)
            sys.exit(1)

        success = self.service.set_reminder(task_id, args.time)
        if success:
            print(f"Task {task_id} reminder set to {args.time}")
        else:
            print(f"Error: Task with ID {task_id} not found", file=sys.stderr)
            sys.exit(1)

    def _handle_upcoming(self, args):
        """Handle the upcoming tasks command."""
        tasks = self.service.get_tasks_due_soon(args.days)

        if not tasks:
            print(f"No tasks due in the next {args.days} day(s).")
            return

        print(f"Tasks due in the next {args.days} day(s):")
        # Enhanced table format with more columns
        print(f"{'ID':<3} {'Status':<8} {'Priority':<8} {'Due Date':<12} {'Recurring':<10} {'Reminder':<12} {'Tags':<15} {'Description':<25}")
        print("-" * 110)

        for task in tasks:
            status = "✓" if task.status == "completed" else "○"
            due_date_str = task.due_date[:10] if task.due_date else "No date"
            recurring_str = task.recurring_pattern if task.recurring_pattern else ""
            reminder_str = task.reminder_time[:10] if task.reminder_time else ""
            tags_str = ",".join(task.tags) if task.tags else ""
            # Truncate description if too long
            desc = task.description[:22] + "..." if len(task.description) > 25 else task.description
            print(f"{task.id:<3} {status:<8} {task.priority:<8} {due_date_str:<12} {recurring_str:<10} {reminder_str:<12} {tags_str:<15} {desc:<25}")

    def _handle_overdue(self, args):
        """Handle the overdue tasks command."""
        tasks = self.service.get_overdue_tasks()

        if not tasks:
            print("No overdue tasks.")
            return

        print("Overdue tasks:")
        # Enhanced table format with more columns
        print(f"{'ID':<3} {'Status':<8} {'Priority':<8} {'Due Date':<12} {'Recurring':<10} {'Reminder':<12} {'Tags':<15} {'Description':<25}")
        print("-" * 110)

        for task in tasks:
            status = "✓" if task.status == "completed" else "○"
            due_date_str = task.due_date[:10] if task.due_date else "No date"
            recurring_str = task.recurring_pattern if task.recurring_pattern else ""
            reminder_str = task.reminder_time[:10] if task.reminder_time else ""
            tags_str = ",".join(task.tags) if task.tags else ""
            # Truncate description if too long
            desc = task.description[:22] + "..." if len(task.description) > 25 else task.description
            print(f"{task.id:<3} {status:<8} {task.priority:<8} {due_date_str:<12} {recurring_str:<10} {reminder_str:<12} {tags_str:<15} {desc:<25}")

    def _handle_interactive(self, args):
        """Handle the interactive mode for step-by-step task creation."""
        print("=== Interactive Todo Task Creation ===")
        print("Let's create a new task step by step...")

        # Get description
        description = input("Enter task description: ").strip()
        if not description:
            print("Task description cannot be empty. Exiting.")
            return

        # Get priority
        print("\nSelect priority level:")
        print("1. High")
        print("2. Medium (default)")
        print("3. Low")
        priority_choice = input("Enter choice (1-3, default 2): ").strip()

        priority_map = {'1': 'high', '2': 'medium', '3': 'low'}
        priority = priority_map.get(priority_choice, 'medium')

        # Get tags
        tags = []
        print("\nEnter tags for the task (press Enter with empty input to finish):")
        tag_count = 0
        while tag_count < 5:  # Limit to 5 tags
            tag = input(f"Tag {tag_count + 1}: ").strip().lower()
            if not tag:
                break
            if tag not in tags:
                tags.append(tag)
                tag_count += 1
            else:
                print("Tag already added.")

        # Get due date
        print("\nDo you want to set a due date?")
        due_date_choice = input("Enter date (YYYY-MM-DD) or 'n' for no due date: ").strip()
        due_date = None
        if due_date_choice.lower() != 'n':
            due_date = due_date_choice

        # Get recurring pattern
        print("\nSelect recurring pattern:")
        print("1. Daily")
        print("2. Weekly")
        print("3. Monthly")
        print("4. Yearly")
        print("5. None (default)")
        recurring_choice = input("Enter choice (1-5, default 5): ").strip()

        recurring_map = {'1': 'daily', '2': 'weekly', '3': 'monthly', '4': 'yearly', '5': 'none'}
        recurring_pattern = recurring_map.get(recurring_choice, 'none')

        # Get reminder time
        print("\nDo you want to set a reminder?")
        reminder_choice = input("Enter time (YYYY-MM-DDTHH:MM:SS) or 'n' for no reminder: ").strip()
        reminder_time = None
        if reminder_choice.lower() != 'n':
            reminder_time = reminder_choice

        # Confirm and create task
        print(f"\nTask Summary:")
        print(f"  Description: {description}")
        print(f"  Priority: {priority}")
        print(f"  Tags: {', '.join(tags) if tags else 'None'}")
        print(f"  Due Date: {due_date if due_date else 'None'}")
        print(f"  Recurring: {recurring_pattern}")
        print(f"  Reminder: {reminder_time if reminder_time else 'None'}")

        confirm = input("\nCreate this task? (y/n, default y): ").strip().lower()
        if confirm in ['', 'y', 'yes']:
            try:
                task = self.service.add_task(
                    description=description,
                    priority=priority,
                    tags=tags,
                    due_date=due_date,
                    recurring_pattern=recurring_pattern if recurring_pattern != 'none' else None,
                    reminder_time=reminder_time
                )
                print(f"Task added successfully with ID: {task.id}")
            except ValueError as e:
                print(f"Error: {str(e)}", file=sys.stderr)
        else:
            print("Task creation cancelled.")

    def _handle_error(self, error: Exception):
        """
        Handle errors with user-friendly messages.

        Args:
            error: The exception that occurred
        """
        print(f"Error: {str(error)}", file=sys.stderr)
        sys.exit(1)


def main():
    """Main entry point for the CLI application."""
    cli = TodoCLI()
    cli.run()


if __name__ == "__main__":
    main()