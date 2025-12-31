import sys
import os

# Set environment to handle Unicode properly on Windows
os.environ['PYTHONIOENCODING'] = 'utf-8'
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

from src.cli.todo_cli import TodoCLI

def run_interactive_demo():
    cli = TodoCLI()

    print("=== Interactive Mode Demo ===")
    print("The interactive mode provides a step-by-step task creation process.")
    print("This is the guided approach to creating tasks with all available options.")

    print("\nTo try the interactive mode, run:")
    print("python main.py interactive")

    print("\nThe interactive mode will guide you through:")
    print("1. Task description")
    print("2. Priority selection (High/Medium/Low)")
    print("3. Adding tags")
    print("4. Setting due date")
    print("5. Setting recurring pattern (Daily/Weekly/Monthly/Yearly/None)")
    print("6. Setting reminder time")
    print("7. Final confirmation before creating the task")

    print("\nThis provides a user-friendly way to create comprehensive tasks")
    print("without needing to remember all the command-line options.")

if __name__ == "__main__":
    run_interactive_demo()