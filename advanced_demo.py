import sys
import os
from datetime import datetime, timedelta

# Set environment to handle Unicode properly on Windows
os.environ['PYTHONIOENCODING'] = 'utf-8'
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

from src.cli.todo_cli import TodoCLI

def run_advanced_demo():
    cli = TodoCLI()

    print("=== Advanced Todo App Demo ===")
    print("Featuring: Recurring Tasks, Due Dates, Reminders, Advanced Filtering")

    # Add tasks with due dates and recurring patterns
    print("\n1. Adding tasks with due dates and recurring patterns:")
    today = datetime.now().date().isoformat()
    next_week = (datetime.now() + timedelta(days=7)).strftime('%Y-%m-%d')

    cli.run(['add', 'Weekly', 'team', 'meeting', '--priority', 'high', '--tag', 'work', '--due-date', next_week, '--recurring', 'weekly'])
    cli.run(['add', 'Daily', 'standup', '--priority', 'medium', '--tag', 'work', '--due-date', today, '--recurring', 'daily'])
    cli.run(['add', 'Pay', 'electricity', 'bill', '--priority', 'high', '--tag', 'personal', '--due-date', next_week, '--reminder', next_week + 'T09:00:00'])
    cli.run(['add', 'Buy', 'groceries', '--priority', 'medium', '--tag', 'home', '--due-date', today])
    cli.run(['add', 'Exercise', '--priority', 'medium', '--tag', 'health', '--recurring', 'daily'])

    # List all tasks
    print("\n2. All tasks with due dates and recurring info:")
    cli.run(['list'])

    # Show upcoming tasks
    print("\n3. Upcoming tasks (next 7 days):")
    cli.run(['upcoming', '--days', '7'])

    # Show overdue tasks (there shouldn't be any yet)
    print("\n4. Overdue tasks:")
    cli.run(['overdue'])

    # Filter tasks due today
    print("\n5. Tasks due today:")
    cli.run(['list', '--due', 'today'])

    # Filter tasks due this week
    print("\n6. Tasks due this week:")
    cli.run(['list', '--due', 'week'])

    # Set due date for existing task
    print("\n7. Setting due date for task #2:")
    cli.run(['due', '2', next_week])

    # Set reminder for existing task
    print("\n8. Setting reminder for task #3:")
    cli.run(['reminder', '3', next_week + 'T08:00:00'])

    # Set recurring pattern for existing task
    print("\n9. Setting recurring pattern for task #4:")
    cli.run(['recurring', '4', 'weekly'])

    # Complete a task (this should trigger recurring logic if implemented)
    print("\n10. Completing task #5 (daily recurring):")
    cli.run(['complete', '5'])

    # Show updated list
    print("\n11. Updated task list:")
    cli.run(['list'])

    # Show tasks with high priority
    print("\n12. High priority tasks:")
    cli.run(['filter', '--priority', 'high'])

    # Search for specific tasks
    print("\n13. Search for 'meeting':")
    cli.run(['search', 'meeting'])

    # Show help
    print("\n14. Help command:")
    cli.run(['help'])

    # Exit command
    print("\n15. Exit command (this would exit, but we'll skip for demo):")
    print("Would exit if this wasn't a demo")

    print("\n=== Advanced Demo Complete ===")
    print("All advanced features demonstrated:")
    print("- Recurring tasks (daily, weekly, monthly, yearly)")
    print("- Due dates and time reminders")
    print("- Advanced filtering (today, week, overdue)")
    print("- Upcoming and overdue task views")
    print("- Enhanced help and exit functionality")

if __name__ == "__main__":
    run_advanced_demo()