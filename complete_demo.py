import sys
import os

# Set environment to handle Unicode properly on Windows
os.environ['PYTHONIOENCODING'] = 'utf-8'
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

from src.cli.todo_cli import TodoCLI

def run_complete_demo():
    cli = TodoCLI()

    print("=== Complete Todo App Demo ===")
    print("Demonstrating all features: basic operations, priorities, tags, search, filter, and sort")

    # Add tasks with various attributes
    print("\n1. Adding tasks with different priorities and tags:")
    cli.run(['add', 'Complete', 'project', 'proposal', '--priority', 'high', '--tag', 'work', '--tag', 'important'])
    cli.run(['add', 'Review', 'code', 'with', 'team', '--priority', 'medium', '--tag', 'work', '--tag', 'review'])
    cli.run(['add', 'Prepare', 'presentation', 'slides', '--priority', 'low', '--tag', 'work'])
    cli.run(['add', 'Buy', 'groceries', '--priority', 'high', '--tag', 'home', '--tag', 'urgent'])
    cli.run(['add', 'Walk', 'the', 'dog', '--priority', 'medium', '--tag', 'home'])

    # List all tasks
    print("\n2. All tasks with details:")
    cli.run(['list'])

    # Sort by priority
    print("\n3. Tasks sorted by priority (high first):")
    cli.run(['list', '--sort', 'priority', '--reverse'])

    # Sort by description
    print("\n4. Tasks sorted alphabetically:")
    cli.run(['list', '--sort', 'description'])

    # Search functionality
    print("\n5. Search for 'code':")
    cli.run(['search', 'code'])

    # Filter by priority
    print("\n6. Filter tasks with high priority:")
    cli.run(['filter', '--priority', 'high'])

    # Filter by tag
    print("\n7. Filter tasks with 'work' tag:")
    cli.run(['filter', '--tag', 'work'])

    # Filter by status
    print("\n8. Filter completed tasks (none yet):")
    cli.run(['filter', '--status', 'completed'])

    # Update priority
    print("\n9. Update task #2 priority to high:")
    cli.run(['priority', '2', 'high'])

    # Add tag to existing task
    print("\n10. Add 'urgent' tag to task #2:")
    cli.run(['tag', '2', 'add', 'urgent'])

    # Complete a task
    print("\n11. Complete task #1:")
    cli.run(['complete', '1'])

    # Show updated list
    print("\n12. Updated task list:")
    cli.run(['list'])

    # Filter completed tasks
    print("\n13. Filter completed tasks:")
    cli.run(['filter', '--status', 'completed'])

    # Filter with multiple criteria
    print("\n14. Filter high priority work tasks:")
    cli.run(['filter', '--priority', 'high', '--tag', 'work'])

    # Remove a tag
    print("\n15. Remove 'urgent' tag from task #2:")
    cli.run(['tag', '2', 'remove', 'urgent'])

    # Final comprehensive list
    print("\n16. Final task list sorted by priority:")
    cli.run(['list', '--sort', 'priority', '--reverse'])

    print("\n=== Demo Complete ===")
    print("All enhanced features demonstrated:")
    print("- Priorities & Tags/Categories")
    print("- Search & Filter by keyword, status, priority, and tag")
    print("- Sort by priority, description, and other criteria")
    print("- All original functionality preserved")

if __name__ == "__main__":
    run_complete_demo()