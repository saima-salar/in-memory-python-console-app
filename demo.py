import sys
import os

# Set environment to handle Unicode properly on Windows
os.environ['PYTHONIOENCODING'] = 'utf-8'
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

from src.cli.todo_cli import TodoCLI

def run_demo():
    cli = TodoCLI()

    print("=== Todo App Demo ===")

    # Add tasks
    print("\n1. Adding tasks:")
    cli.run(['add', 'Complete', 'project', 'proposal'])
    cli.run(['add', 'Review', 'code', 'with', 'team'])
    cli.run(['add', 'Prepare', 'presentation', 'slides'])

    # List tasks
    print("\n2. Listing all tasks:")
    cli.run(['list'])

    # Complete a task
    print("\n3. Completing task #1:")
    cli.run(['complete', '1'])

    # List tasks again
    print("\n4. Listing tasks after completion:")
    cli.run(['list'])

    # Update a task
    print("\n5. Updating task #2:")
    cli.run(['update', '2', 'Review', 'code', 'with', 'development', 'team'])

    # Final list
    print("\n6. Final task list:")
    cli.run(['list'])

    # Delete a task
    print("\n7. Deleting task #3:")
    cli.run(['delete', '3'])

    # Final list
    print("\n8. Final task list after deletion:")
    cli.run(['list'])

if __name__ == "__main__":
    run_demo()