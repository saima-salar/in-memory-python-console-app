"""
Unit tests for the TodoTask model.
Tests all functionality of the TodoTask data model.
"""
import unittest
from src.models.todo import TodoTask


class TestTodoTask(unittest.TestCase):
    """Test cases for the TodoTask class."""

    def test_create_task_success(self):
        """Test creating a task with valid parameters."""
        task_id = 123
        description = "Test description"
        task = TodoTask(id=task_id, description=description)

        self.assertEqual(task.id, task_id)
        self.assertEqual(task.description, description)
        self.assertEqual(task.status, "pending")

    def test_create_task_with_status(self):
        """Test creating a task with a specific status."""
        task_id = 123
        description = "Test description"
        task = TodoTask(id=task_id, description=description, status="completed")

        self.assertEqual(task.id, task_id)
        self.assertEqual(task.description, description)
        self.assertEqual(task.status, "completed")

    def test_create_task_negative_id_raises_error(self):
        """Test creating a task with negative ID raises ValueError."""
        with self.assertRaises(ValueError) as context:
            TodoTask(id=-1, description="Test description")

        self.assertIn("ID cannot be negative", str(context.exception))

    def test_create_task_empty_description_raises_error(self):
        """Test creating a task with empty description raises ValueError."""
        with self.assertRaises(ValueError) as context:
            TodoTask(id=123, description="")

        self.assertIn("Description cannot be empty", str(context.exception))

    def test_complete(self):
        """Test completing a task updates its status."""
        task = TodoTask(id=123, description="Test task")
        self.assertEqual(task.status, "pending")

        task.complete()
        self.assertEqual(task.status, "completed")

    def test_update_description_success(self):
        """Test updating task description updates the description."""
        task = TodoTask(id=123, description="Original description")
        new_description = "New description"

        task.update_description(new_description)

        self.assertEqual(task.description, new_description)

    def test_update_description_empty_raises_error(self):
        """Test updating task with empty description raises ValueError."""
        task = TodoTask(id=123, description="Original description")

        with self.assertRaises(ValueError) as context:
            task.update_description("")

        self.assertIn("Description cannot be empty", str(context.exception))

        with self.assertRaises(ValueError) as context:
            task.update_description("   ")

        self.assertIn("Description cannot be empty", str(context.exception))

    def test_update_description_too_long_raises_error(self):
        """Test updating task with too long description raises ValueError."""
        task = TodoTask(id=123, description="Original description")
        long_description = "A" * 1001  # 1001 characters

        with self.assertRaises(ValueError) as context:
            task.update_description(long_description)

        self.assertIn("Description cannot exceed 1000 characters", str(context.exception))

    def test_create_task_description_too_long_raises_error(self):
        """Test creating task with too long description raises ValueError."""
        long_description = "A" * 1001  # 1001 characters

        with self.assertRaises(ValueError) as context:
            TodoTask(id=123, description=long_description)

        self.assertIn("Description cannot exceed 1000 characters", str(context.exception))

    def test_invalid_status_raises_error(self):
        """Test creating task with invalid status raises ValueError."""
        with self.assertRaises(ValueError) as context:
            TodoTask(id=123, description="Test description", status="invalid")

        self.assertIn("Status must be 'pending' or 'completed'", str(context.exception))


if __name__ == '__main__':
    unittest.main()