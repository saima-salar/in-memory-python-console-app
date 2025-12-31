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

    print("=== Enhanced Todo App Demo ===")

    # Add tasks with priorities and tags
    print("\n1. Adding tasks with priorities and tags:")
    cli.run(['add', 'Complete', 'project', 'proposal', '--priority', 'high', '--tag', 'work'])
    cli.run(['add', 'Review', 'code', 'with', 'team', '--priority', 'medium', '--tag', 'work', '--tag', 'review'])
    cli.run(['add', 'Prepare', 'presentation', 'slides', '--priority', 'low', '--tag', 'work'])
    cli.run(['add', 'Buy', 'groceries', '--priority', 'high', '--tag', 'home'])
    cli.run(['add', 'Walk', 'the', 'dog', '--priority', 'medium', '--tag', 'home'])

    # List all tasks
    print("\n2. Listing all tasks:")
    cli.run(['list'])

    # List tasks sorted by priority
    print("\n3. Listing tasks sorted by priority:")
    cli.run(['list', '--sort', 'priority'])

    # Complete a task
    print("\n4. Completing task #1:")
    cli.run(['complete', '1'])

    # Update priority of a task
    print("\n5. Updating priority of task #2 to high:")
    cli.run(['priority', '2', 'high'])

    # Add a tag to a task
    print("\n6. Adding 'urgent' tag to task #2:")
    cli.run(['tag', '2', 'add', 'urgent'])

    # List tasks again to see changes
    print("\n7. Listing all tasks after updates:")
    cli.run(['list'])

    # Search tasks
    print("\n8. Searching for 'code':")
    cli.run(['search', 'code'])

    # Filter tasks by priority
    print("\n9. Filtering tasks with high priority:")
    cli.run(['filter', '--priority', 'high'])

    # Filter tasks by tag
    print("\n10. Filtering tasks with 'work' tag:")
    cli.run(['filter', '--tag', 'work'])

    # Filter tasks by status
    print("\n11. Filtering completed tasks:")
    cli.run(['filter', '--status', 'completed'])

    # List tasks sorted by description
    print("\n12. Listing tasks sorted alphabetically:")
    cli.run(['list', '--sort', 'description'])

    # Remove a tag
    print("\n13. Removing 'urgent' tag from task #2:")
    cli.run(['tag', '2', 'remove', 'urgent'])

    # Final list
    print("\n14. Final task list:")
    cli.run(['list'])

if __name__ == "__main__":
    run_demo()