"""
Unit tests for the TodoService class.
"""
import unittest
from src.services.todo_service import TodoService
from src.lib.storage import InMemoryStorage


class TestTodoService(unittest.TestCase):
    """
    Test cases for the TodoService class.
    """

    def setUp(self):
        """
        Set up test fixtures before each test method.
        """
        self.storage = InMemoryStorage()
        self.service = TodoService(self.storage)

    def test_add_task_success(self):
        """
        Test adding a task successfully.
        """
        description = "Test task description"
        task = self.service.add_task(description)

        self.assertIsNotNone(task)
        self.assertEqual(task.description, description)
        self.assertEqual(task.status, "pending")
        self.assertGreater(task.id, 0)

    def test_add_task_empty_description(self):
        """
        Test adding a task with empty description raises ValueError.
        """
        with self.assertRaises(ValueError) as context:
            self.service.add_task("")

        self.assertIn("Task description cannot be empty", str(context.exception))

    def test_add_task_whitespace_description(self):
        """
        Test adding a task with whitespace-only description raises ValueError.
        """
        with self.assertRaises(ValueError) as context:
            self.service.add_task("   ")

        self.assertIn("Task description cannot be empty", str(context.exception))

    def test_add_task_long_description(self):
        """
        Test adding a task with description exceeding 1000 characters raises ValueError.
        """
        long_description = "A" * 1001  # 1001 characters

        with self.assertRaises(ValueError) as context:
            self.service.add_task(long_description)

        self.assertIn("Task description cannot exceed 1000 characters", str(context.exception))

    def test_list_tasks_initially_empty(self):
        """
        Test that initially there are no tasks.
        """
        tasks = self.service.list_tasks()
        self.assertEqual(len(tasks), 0)

    def test_list_tasks_after_adding(self):
        """
        Test that tasks appear in the list after adding them.
        """
        description = "Test task"
        added_task = self.service.add_task(description)

        tasks = self.service.list_tasks()

        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0].id, added_task.id)
        self.assertEqual(tasks[0].description, description)

    def test_get_task_by_id(self):
        """
        Test retrieving a task by its ID.
        """
        added_task = self.service.add_task("Test task")

        retrieved_task = self.service.get_task(added_task.id)

        self.assertIsNotNone(retrieved_task)
        self.assertEqual(retrieved_task.id, added_task.id)
        self.assertEqual(retrieved_task.description, "Test task")

    def test_get_nonexistent_task(self):
        """
        Test retrieving a task that doesn't exist returns None.
        """
        retrieved_task = self.service.get_task(999)

        self.assertIsNone(retrieved_task)

    def test_complete_task_success(self):
        """
        Test completing a task successfully.
        """
        task = self.service.add_task("Test task")

        result = self.service.complete_task(task.id)

        self.assertTrue(result)

        # Verify the task is actually completed
        updated_task = self.service.get_task(task.id)
        self.assertEqual(updated_task.status, "completed")

    def test_complete_nonexistent_task(self):
        """
        Test completing a non-existent task returns False.
        """
        result = self.service.complete_task(999)

        self.assertFalse(result)

    def test_update_task_success(self):
        """
        Test updating a task description successfully.
        """
        task = self.service.add_task("Original task")
        new_description = "Updated task description"

        result = self.service.update_task(task.id, new_description)

        self.assertTrue(result)

        # Verify the task description was updated
        updated_task = self.service.get_task(task.id)
        self.assertEqual(updated_task.description, new_description)

    def test_update_task_empty_description(self):
        """
        Test updating a task with empty description raises ValueError.
        """
        task = self.service.add_task("Original task")

        with self.assertRaises(ValueError) as context:
            self.service.update_task(task.id, "")

        self.assertIn("Task description cannot be empty", str(context.exception))

    def test_update_nonexistent_task(self):
        """
        Test updating a non-existent task returns False.
        """
        result = self.service.update_task(999, "New description")

        self.assertFalse(result)

    def test_delete_task_success(self):
        """
        Test deleting a task successfully.
        """
        task = self.service.add_task("Test task")

        result = self.service.delete_task(task.id)

        self.assertTrue(result)

        # Verify the task is no longer in storage
        remaining_tasks = self.service.list_tasks()
        self.assertEqual(len(remaining_tasks), 0)

    def test_delete_nonexistent_task(self):
        """
        Test deleting a non-existent task returns False.
        """
        result = self.service.delete_task(999)

        self.assertFalse(result)


if __name__ == '__main__':
    unittest.main()