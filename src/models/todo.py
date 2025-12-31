"""
Todo Task Model
Defines the structure and validation for todo tasks in the application.
"""
from dataclasses import dataclass
from typing import Optional, List
from datetime import datetime


@dataclass
class TodoTask:
    """
    Represents a single todo task with ID, description, status, and timestamps.
    """
    id: int
    description: str
    status: str = "pending"
    priority: str = "medium"  # high, medium, low
    tags: List[str] = None   # list of tags/labels
    due_date: Optional[str] = None  # ISO format date string
    created_at: str = None
    completed_at: Optional[str] = None
    # New fields for advanced features
    recurring_pattern: Optional[str] = None  # daily, weekly, monthly, yearly
    next_occurrence: Optional[str] = None    # ISO format date string for next occurrence
    reminder_time: Optional[str] = None      # ISO format date string for reminder

    def __post_init__(self):
        """Validate the task after initialization."""
        if self.created_at is None:
            self.created_at = datetime.now().isoformat()

        if self.tags is None:
            self.tags = []

        if self.status not in ["pending", "completed"]:
            raise ValueError(f"Status must be 'pending' or 'completed', got '{self.status}'")

        if self.priority not in ["high", "medium", "low"]:
            raise ValueError(f"Priority must be 'high', 'medium', or 'low', got '{self.priority}'")

        if self.recurring_pattern and self.recurring_pattern not in ["daily", "weekly", "monthly", "yearly", "none"]:
            raise ValueError(f"Recurring pattern must be 'daily', 'weekly', 'monthly', 'yearly', or 'none', got '{self.recurring_pattern}'")

        if not self.description or len(self.description.strip()) == 0:
            raise ValueError("Description cannot be empty")

        if len(self.description) > 1000:
            raise ValueError("Description cannot exceed 1000 characters")

        # Only validate ID if it's not zero (0 is used as placeholder for auto-assignment)
        if self.id < 0:
            raise ValueError("ID cannot be negative")

        # Validate tags
        for tag in self.tags:
            if not isinstance(tag, str) or len(tag.strip()) == 0:
                raise ValueError(f"Tags must be non-empty strings, got '{tag}'")

    def complete(self):
        """Mark the task as completed and set the completion timestamp."""
        self.status = "completed"
        self.completed_at = datetime.now().isoformat()

        # If this is a recurring task, schedule the next occurrence
        if self.recurring_pattern and self.recurring_pattern != "none":
            self.schedule_next_occurrence()

    def schedule_next_occurrence(self):
        """Schedule the next occurrence based on the recurring pattern."""
        if not self.recurring_pattern or self.recurring_pattern == "none":
            return

        from datetime import datetime, timedelta
        current_date = datetime.fromisoformat(self.due_date) if self.due_date else datetime.now()

        if self.recurring_pattern == "daily":
            next_date = current_date + timedelta(days=1)
        elif self.recurring_pattern == "weekly":
            next_date = current_date + timedelta(weeks=1)
        elif self.recurring_pattern == "monthly":
            # Add one month (approximate)
            next_date = current_date + timedelta(days=30)
        elif self.recurring_pattern == "yearly":
            # Add one year (approximate)
            next_date = current_date + timedelta(days=365)
        else:
            return

        self.next_occurrence = next_date.isoformat()

    def update_description(self, new_description: str):
        """Update the task description with validation."""
        if not new_description or len(new_description.strip()) == 0:
            raise ValueError("Description cannot be empty")

        if len(new_description) > 1000:
            raise ValueError("Description cannot exceed 1000 characters")

        self.description = new_description

    def update_priority(self, new_priority: str):
        """Update the task priority with validation."""
        if new_priority not in ["high", "medium", "low"]:
            raise ValueError(f"Priority must be 'high', 'medium', or 'low', got '{new_priority}'")
        self.priority = new_priority

    def set_recurring_pattern(self, pattern: str):
        """Set the recurring pattern for the task."""
        if pattern not in ["daily", "weekly", "monthly", "yearly", "none"]:
            raise ValueError(f"Recurring pattern must be 'daily', 'weekly', 'monthly', 'yearly', or 'none', got '{pattern}'")
        self.recurring_pattern = pattern

    def set_due_date(self, due_date: str):
        """Set the due date for the task."""
        try:
            # Validate that it's a proper ISO format date
            datetime.fromisoformat(due_date.replace('Z', '+00:00'))
            self.due_date = due_date
        except ValueError:
            raise ValueError(f"Due date must be in ISO format (YYYY-MM-DD or YYYY-MM-DDTHH:MM:SS), got '{due_date}'")

    def set_reminder(self, reminder_time: str):
        """Set the reminder time for the task."""
        try:
            # Validate that it's a proper ISO format date/time
            datetime.fromisoformat(reminder_time.replace('Z', '+00:00'))
            self.reminder_time = reminder_time
        except ValueError:
            raise ValueError(f"Reminder time must be in ISO format, got '{reminder_time}'")

    def add_tag(self, tag: str):
        """Add a tag to the task if it doesn't already exist."""
        if not isinstance(tag, str) or len(tag.strip()) == 0:
            raise ValueError("Tag must be a non-empty string")

        tag = tag.strip().lower()
        if tag not in self.tags:
            self.tags.append(tag)

    def remove_tag(self, tag: str):
        """Remove a tag from the task."""
        if tag in self.tags:
            self.tags.remove(tag)