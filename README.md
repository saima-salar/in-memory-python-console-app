# Advanced Todo CLI Application

A feature-rich, persistent todo command-line application built with Python. This application provides a comprehensive task management system with advanced features while maintaining a simple command-line interface.

## 🌟 Features

- **Basic Operations**: Add, list, complete, update, delete tasks
- **Priority Management**: Assign high, medium, or low priority levels
- **Tagging System**: Categorize tasks with custom tags
- **Advanced Search & Filter**: Search by keyword, filter by status, priority, or tag
- **Sorting**: Sort tasks by priority, description, or due date
- **Recurring Tasks**: Auto-reschedule repeating tasks (daily, weekly, monthly, yearly)
- **Due Dates & Reminders**: Set deadlines and reminder times
- **Advanced Filtering**: Filter by due date (today, week, overdue)
- **Upcoming & Overdue Views**: See what's coming up or overdue
- **Persistent Storage**: Data persists between sessions in todo_data.json
- **Interactive Mode**: Step-by-step guided task creation
- **Enhanced Display**: Clear table format showing all task information

## 🚀 Installation

```bash
# Clone the repository
git clone <your-repo-url>
cd <repo-name>

# Install in development mode (optional)
pip install -e .
```

## 📖 Usage

### Basic Commands

```bash
# Add a task
python main.py add "Task description"

# Add a task with options
python main.py add "Weekly meeting" --priority high --tag work --due-date 2025-01-15 --recurring weekly

# List all tasks
python main.py list

# List with sorting
python main.py list --sort priority
python main.py list --sort description

# List with due date filtering
python main.py list --due today      # Tasks due today
python main.py list --due week       # Tasks due this week
python main.py list --due overdue    # Overdue tasks

# Complete a task
python main.py complete 1

# Update a task
python main.py update 1 "New description"
python main.py priority 1 high

# Add/remove tags
python main.py tag 1 add "important"
python main.py tag 1 remove "important"
```

### Advanced Features

```bash
# Set due date and reminder
python main.py due 1 2025-01-15
python main.py reminder 1 2025-01-15T09:00:00

# Set recurring pattern
python main.py recurring 1 weekly

# Search and filter
python main.py search "meeting"
python main.py filter --priority high --tag work

# View upcoming/overdue tasks
python main.py upcoming --days 7
python main.py overdue
```

### Interactive Mode

```bash
# Step-by-step guided task creation
python main.py create
# or
python main.py add (without description to trigger interactive mode)
```

### Enhanced Display Format

All list commands show tasks in a clear table format:

```
ID  Status   Priority Due Date     Recurring  Reminder     Tags            Description
----------------------------------------------------------------------------------------------------
1   [X]      high     2025-01-15   weekly     2025-01-14   work,urgent     Complete project proposal
2   [ ]      medium   2025-01-20              2025-01-19   personal        Buy groceries
3   [ ]      low                   daily                   health          Exercise
```

## 🛠️ Commands Reference

### Task Management
- `add` - Add a new task with description and optional parameters
- `create` - Interactive step-by-step task creation
- `list` - List all tasks with advanced filtering and sorting
- `complete` - Mark a task as completed
- `update` - Update task description
- `delete` - Delete a task

### Priority & Categories
- `priority` - Update task priority
- `tag` - Add/remove tags from tasks

### Advanced Features
- `recurring` - Set recurring pattern for tasks
- `due` - Set due date for tasks
- `reminder` - Set reminder time for tasks
- `search` - Search tasks by keyword
- `filter` - Filter tasks by criteria
- `upcoming` - Show upcoming tasks
- `overdue` - Show overdue tasks

### Utility
- `interactive` - Interactive mode for task creation
- `help` - Show help information
- `exit` - Exit the application

## 📁 Project Structure

```
├── main.py                 # Main entry point
├── src/
│   ├── cli/
│   │   └── todo_cli.py   # Command-line interface
│   ├── models/
│   │   └── todo.py       # Task data model
│   ├── services/
│   │   └── todo_service.py # Business logic
│   └── lib/
│       └── storage.py      # Persistent storage
├── demo.py               # Basic demo
├── enhanced_demo.py      # Enhanced features demo
├── advanced_demo.py      # Advanced features demo
├── interactive_demo.py   # Interactive mode demo
├── step_by_step_demo.py  # Step-by-step demo
├── enhanced_display_demo.py # Enhanced display demo
├── todo_data.json        # Persistent data storage
└── README.md
```

## 🧪 Demos

Run any of these demo scripts to see features in action:

```bash
python demo.py                    # Basic functionality
python enhanced_demo.py          # Enhanced features
python advanced_demo.py          # Advanced features
python interactive_demo.py       # Interactive mode
python step_by_step_demo.py      # Step-by-step process
python enhanced_display_demo.py  # Enhanced table format
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Commit your changes (`git commit -m 'Add some amazing feature'`)
5. Push to the branch (`git push origin feature/amazing-feature`)
6. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

If you encounter any issues or have questions, please open an issue in the repository.