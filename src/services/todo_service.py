"""
Todo Service Module
Provides business logic for todo operations including add, list, update, delete, complete, priority, tags, search, and sort.
"""
from typing import List, Optional
from src.models.todo import TodoTask
from src.lib.storage import PersistentStorage


class TodoService:
    """
    Service class that handles all business logic for todo operations.
    """

    def __init__(self, storage: PersistentStorage = None):
        """
        Initialize the service with storage.

        Args:
            storage: Persistent storage instance (creates new one if None)
        """
        self.storage = storage or PersistentStorage()

    def add_task(self, description: str, priority: str = "medium", tags: List[str] = None, due_date: str = None,
                 recurring_pattern: str = None, reminder_time: str = None) -> TodoTask:
        """
        Add a new task with the given description and optional parameters.

        Args:
            description: Description of the task
            priority: Priority level ('high', 'medium', 'low')
            tags: List of tags/labels for the task
            due_date: Due date in ISO format (optional)
            recurring_pattern: Recurring pattern ('daily', 'weekly', 'monthly', 'yearly', 'none')
            reminder_time: Reminder time in ISO format (optional)

        Returns:
            The created task with assigned ID

        Raises:
            ValueError: If description is empty or too long, or invalid priority
        """
        if not description or len(description.strip()) == 0:
            raise ValueError("Task description cannot be empty")

        if len(description) > 1000:
            raise ValueError("Task description cannot exceed 1000 characters")

        if priority and priority not in ["high", "medium", "low"]:
            raise ValueError("Priority must be 'high', 'medium', or 'low'")

        if recurring_pattern and recurring_pattern not in ["daily", "weekly", "monthly", "yearly", "none"]:
            raise ValueError("Recurring pattern must be 'daily', 'weekly', 'monthly', 'yearly', or 'none'")

        # Create a new task with ID 0 (will be assigned automatically)
        task = TodoTask(
            id=0,
            description=description.strip(),
            priority=priority if priority else "medium",
            tags=tags if tags else [],
            due_date=due_date,
            recurring_pattern=recurring_pattern
        )

        if reminder_time:
            task.set_reminder(reminder_time)

        return self.storage.add_task(task)

    def list_tasks(self) -> List[TodoTask]:
        """
        List all tasks.

        Returns:
            List of all tasks
        """
        return self.storage.get_all_tasks()

    def get_task(self, task_id: int) -> Optional[TodoTask]:
        """
        Get a specific task by ID.

        Args:
            task_id: ID of the task to retrieve

        Returns:
            The task if found, None otherwise
        """
        return self.storage.get_task(task_id)

    def update_task(self, task_id: int, description: str = None) -> bool:
        """
        Update a task's description.

        Args:
            task_id: ID of the task to update
            description: New description for the task (optional)

        Returns:
            True if update was successful, False otherwise

        Raises:
            ValueError: If description is empty or too long
        """
        existing_task = self.storage.get_task(task_id)
        if existing_task is None:
            return False

        if description is not None:
            if not description or len(description.strip()) == 0:
                raise ValueError("Task description cannot be empty")

            if len(description) > 1000:
                raise ValueError("Task description cannot exceed 1000 characters")

            # Update the task's description
            existing_task.update_description(description.strip())

        return self.storage.update_task(task_id, existing_task)

    def update_task_priority(self, task_id: int, priority: str) -> bool:
        """
        Update a task's priority.

        Args:
            task_id: ID of the task to update
            priority: New priority ('high', 'medium', 'low')

        Returns:
            True if update was successful, False otherwise

        Raises:
            ValueError: If priority is invalid
        """
        existing_task = self.storage.get_task(task_id)
        if existing_task is None:
            return False

        existing_task.update_priority(priority)
        return self.storage.update_task(task_id, existing_task)

    def add_task_tag(self, task_id: int, tag: str) -> bool:
        """
        Add a tag to a task.

        Args:
            task_id: ID of the task to update
            tag: Tag to add

        Returns:
            True if update was successful, False otherwise
        """
        existing_task = self.storage.get_task(task_id)
        if existing_task is None:
            return False

        existing_task.add_tag(tag)
        return self.storage.update_task(task_id, existing_task)

    def remove_task_tag(self, task_id: int, tag: str) -> bool:
        """
        Remove a tag from a task.

        Args:
            task_id: ID of the task to update
            tag: Tag to remove

        Returns:
            True if update was successful, False otherwise
        """
        existing_task = self.storage.get_task(task_id)
        if existing_task is None:
            return False

        existing_task.remove_tag(tag)
        return self.storage.update_task(task_id, existing_task)

    def complete_task(self, task_id: int) -> bool:
        """
        Mark a task as completed.

        Args:
            task_id: ID of the task to mark as completed

        Returns:
            True if completion was successful, False otherwise
        """
        task = self.storage.get_task(task_id)
        if task is None:
            return False

        task.complete()
        return self.storage.update_task(task_id, task)

    def get_next_id(self) -> int:
        """
        Get the next available task ID.

        Returns:
            The next available ID
        """
        return self.storage.get_next_id()

    def search_tasks(self, keyword: str) -> List[TodoTask]:
        """
        Search tasks by keyword in description.

        Args:
            keyword: Keyword to search for

        Returns:
            List of matching tasks
        """
        all_tasks = self.storage.get_all_tasks()
        keyword_lower = keyword.lower()
        return [task for task in all_tasks if keyword_lower in task.description.lower()]

    def filter_tasks(self, status: str = None, priority: str = None, tag: str = None) -> List[TodoTask]:
        """
        Filter tasks by status, priority, or tag.

        Args:
            status: Filter by status ('pending', 'completed')
            priority: Filter by priority ('high', 'medium', 'low')
            tag: Filter by tag

        Returns:
            List of matching tasks
        """
        all_tasks = self.storage.get_all_tasks()
        filtered_tasks = all_tasks

        if status:
            filtered_tasks = [task for task in filtered_tasks if task.status == status]

        if priority:
            filtered_tasks = [task for task in filtered_tasks if task.priority == priority]

        if tag:
            tag_lower = tag.lower()
            filtered_tasks = [task for task in filtered_tasks if tag_lower in [t.lower() for t in task.tags]]

        return filtered_tasks

    def sort_tasks(self, by: str, reverse: bool = False) -> List[TodoTask]:
        """
        Sort tasks by specified criteria.

        Args:
            by: Sort by 'due_date', 'priority', or 'description'
            reverse: Sort in reverse order

        Returns:
            List of sorted tasks
        """
        all_tasks = self.storage.get_all_tasks()

        if by == 'due_date':
            # Sort by due date, with None values at the end
            return sorted(all_tasks, key=lambda t: (t.due_date is None, t.due_date), reverse=reverse)
        elif by == 'priority':
            # Define priority order: high > medium > low
            priority_order = {'high': 3, 'medium': 2, 'low': 1}
            return sorted(all_tasks, key=lambda t: priority_order.get(t.priority, 0), reverse=reverse)
        elif by == 'description':
            return sorted(all_tasks, key=lambda t: t.description.lower(), reverse=reverse)
        else:
            # Default sort by ID
            return sorted(all_tasks, key=lambda t: t.id, reverse=reverse)

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task.

        Args:
            task_id: ID of the task to delete

        Returns:
            True if deletion was successful, False otherwise
        """
        return self.storage.delete_task(task_id)

    def set_recurring_pattern(self, task_id: int, pattern: str) -> bool:
        """
        Set the recurring pattern for a task.

        Args:
            task_id: ID of the task to update
            pattern: Recurring pattern ('daily', 'weekly', 'monthly', 'yearly', 'none')

        Returns:
            True if update was successful, False otherwise
        """
        existing_task = self.storage.get_task(task_id)
        if existing_task is None:
            return False

        existing_task.set_recurring_pattern(pattern)
        return self.storage.update_task(task_id, existing_task)

    def set_due_date(self, task_id: int, due_date: str) -> bool:
        """
        Set the due date for a task.

        Args:
            task_id: ID of the task to update
            due_date: Due date in ISO format

        Returns:
            True if update was successful, False otherwise
        """
        existing_task = self.storage.get_task(task_id)
        if existing_task is None:
            return False

        existing_task.set_due_date(due_date)
        return self.storage.update_task(task_id, existing_task)

    def set_reminder(self, task_id: int, reminder_time: str) -> bool:
        """
        Set the reminder time for a task.

        Args:
            task_id: ID of the task to update
            reminder_time: Reminder time in ISO format

        Returns:
            True if update was successful, False otherwise
        """
        existing_task = self.storage.get_task(task_id)
        if existing_task is None:
            return False

        existing_task.set_reminder(reminder_time)
        return self.storage.update_task(task_id, existing_task)

    def get_tasks_due_soon(self, days: int = 1) -> List[TodoTask]:
        """
        Get tasks that are due soon.

        Args:
            days: Number of days to look ahead (default 1 for today)

        Returns:
            List of tasks due within the specified number of days
        """
        from datetime import datetime, timedelta
        all_tasks = self.storage.get_all_tasks()

        # Filter for pending tasks with due dates
        due_tasks = []
        now = datetime.now()
        future_date = now + timedelta(days=days)

        for task in all_tasks:
            if task.due_date and task.status == "pending":
                try:
                    task_due = datetime.fromisoformat(task.due_date.replace('Z', '+00:00'))
                    if now <= task_due <= future_date:
                        due_tasks.append(task)
                except ValueError:
                    # Skip invalid date formats
                    continue

        return due_tasks

    def get_overdue_tasks(self) -> List[TodoTask]:
        """
        Get tasks that are overdue.

        Returns:
            List of overdue tasks
        """
        from datetime import datetime
        all_tasks = self.storage.get_all_tasks()

        overdue_tasks = []
        now = datetime.now()

        for task in all_tasks:
            if task.due_date and task.status == "pending":
                try:
                    task_due = datetime.fromisoformat(task.due_date.replace('Z', '+00:00'))
                    if task_due < now:
                        overdue_tasks.append(task)
                except ValueError:
                    # Skip invalid date formats
                    continue

        return overdue_tasks

    def process_recurring_tasks(self):
        """
        Process recurring tasks and create next occurrences if needed.
        This should be called periodically to handle recurring tasks.
        """
        all_tasks = self.storage.get_all_tasks()

        for task in all_tasks:
            if (task.status == "completed" and
                task.recurring_pattern and
                task.recurring_pattern != "none" and
                task.next_occurrence):

                # Create a new instance of the recurring task
                new_task = TodoTask(
                    id=0,  # Will get a new ID
                    description=task.description,
                    priority=task.priority,
                    tags=task.tags.copy(),
                    due_date=task.next_occurrence,
                    recurring_pattern=task.recurring_pattern,
                    reminder_time=task.reminder_time
                )

                # Add the new occurrence to storage
                self.storage.add_task(new_task)

                # Update the original task's next occurrence
                task.schedule_next_occurrence()
                self.storage.update_task(task.id, task)