"""
Unit tests for the InMemoryStorage class.
Tests all functionality of the in-memory storage system.
"""
import unittest
from src.lib.storage import InMemoryStorage
from src.models.todo import TodoTask


class TestInMemoryStorage(unittest.TestCase):
    """Test cases for the InMemoryStorage class."""

    def setUp(self):
        """Set up test fixtures before each test method."""
        self.storage = InMemoryStorage()

    def test_add_task_success(self):
        """Test adding a task successfully stores it."""
        task = TodoTask(id=123, description="Test task")
        result = self.storage.add_task(task)

        self.assertIs(result, task)
        self.assertIs(self.storage.get_task(123), task)

    def test_get_task_found(self):
        """Test getting an existing task returns the correct task."""
        task = TodoTask(id=123, description="Test task")
        self.storage.add_task(task)

        retrieved_task = self.storage.get_task(123)

        self.assertIs(retrieved_task, task)

    def test_get_task_not_found_returns_none(self):
        """Test getting a non-existent task returns None."""
        result = self.storage.get_task(999)
        self.assertIsNone(result)

    def test_get_all_tasks_empty(self):
        """Test getting all tasks when none exist returns empty list."""
        tasks = self.storage.get_all_tasks()
        self.assertEqual(tasks, [])

    def test_get_all_tasks_with_tasks(self):
        """Test getting all tasks returns all stored tasks."""
        task1 = TodoTask(id=1, description="Task 1")
        task2 = TodoTask(id=2, description="Task 2")

        self.storage.add_task(task1)
        self.storage.add_task(task2)

        tasks = self.storage.get_all_tasks()

        self.assertEqual(len(tasks), 2)
        self.assertIn(task1, tasks)
        self.assertIn(task2, tasks)

    def test_update_task_success(self):
        """Test updating an existing task updates it in storage."""
        original_task = TodoTask(id=123, description="Original")
        self.storage.add_task(original_task)

        updated_task = TodoTask(id=123, description="Updated", status="completed")
        result = self.storage.update_task(123, updated_task)

        self.assertTrue(result)  # Now returns boolean
        self.assertIs(self.storage.get_task(123), updated_task)

    def test_update_task_not_found_returns_false(self):
        """Test updating a non-existent task returns False."""
        task = TodoTask(id=123, description="Test task")
        result = self.storage.update_task(123, task)

        self.assertFalse(result)  # Now returns boolean

    def test_delete_task_success(self):
        """Test deleting an existing task removes it from storage."""
        task = TodoTask(id=123, description="Test task")
        self.storage.add_task(task)

        result = self.storage.delete_task(123)

        self.assertTrue(result)
        self.assertIsNone(self.storage.get_task(123))

    def test_delete_task_not_found_returns_false(self):
        """Test deleting a non-existent task returns False."""
        result = self.storage.delete_task(999)
        self.assertFalse(result)

    def test_clear_all(self):
        """Test clearing all tasks removes all tasks from storage."""
        task1 = TodoTask(id=1, description="Task 1")
        task2 = TodoTask(id=2, description="Task 2")

        self.storage.add_task(task1)
        self.storage.add_task(task2)

        self.storage.clear_all()

        self.assertEqual(len(self.storage.get_all_tasks()), 0)
        self.assertIsNone(self.storage.get_task(1))
        self.assertIsNone(self.storage.get_task(2))

    def test_get_next_id(self):
        """Test getting the next available ID."""
        next_id = self.storage.get_next_id()
        self.assertEqual(next_id, 1)

        # Add a task with ID 1
        task = TodoTask(id=1, description="Test task")
        self.storage.add_task(task)

        # Next ID should now be 2
        next_id = self.storage.get_next_id()
        self.assertEqual(next_id, 2)

    def test_add_task_with_zero_id_assigns_next_id(self):
        """Test adding a task with ID 0 assigns the next available ID."""
        task = TodoTask(id=0, description="Test task")
        result = self.storage.add_task(task)

        self.assertEqual(result.id, 1)
        self.assertEqual(self.storage.get_next_id(), 2)


if __name__ == '__main__':
    unittest.main()