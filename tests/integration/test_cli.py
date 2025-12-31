"""
Integration tests for the CLI application.
Tests the full user workflow and command execution.
"""
import pytest
import sys
from io import StringIO
from unittest.mock import patch
from src.cli.todo_cli import TodoCLI


class TestCLIFunctionality:
    """Integration tests for the CLI functionality."""

    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.cli = TodoCLI()

    def test_add_command_success(self, capsys):
        """Test adding a task via CLI command."""
        with patch('sys.argv', ['todo', 'add', 'Test', 'task', 'description']):
            self.cli.run(['add', 'Test', 'task', 'description'])

        captured = capsys.readouterr()
        assert "Task added successfully" in captured.out
        assert "ID:" in captured.out

    def test_add_command_empty_description(self, capsys):
        """Test adding a task with empty description shows error."""
        with patch('sys.argv', ['todo', 'add']):
            try:
                self.cli.run(['add'])
            except SystemExit:
                pass  # Expected to exit with error

        captured = capsys.readouterr()
        assert "Error:" in captured.err
        assert "Please provide a task description" in captured.err

    def test_list_command_empty(self, capsys):
        """Test listing tasks when no tasks exist."""
        with patch('sys.argv', ['todo', 'list']):
            self.cli.run(['list'])

        captured = capsys.readouterr()
        assert "No tasks found." in captured.out

    def test_list_command_with_tasks(self, capsys):
        """Test listing tasks when tasks exist."""
        # Add a task first
        self.cli.service.add_task("Test task")

        with patch('sys.argv', ['todo', 'list']):
            self.cli.run(['list'])

        captured = capsys.readouterr()
        assert "ID" in captured.out
        assert "Status" in captured.out
        assert "Description" in captured.out
        assert "Test task" in captured.out

    def test_complete_command_success(self, capsys):
        """Test completing a task via CLI command."""
        # Add a task first
        task = self.cli.service.add_task("Test task")

        with patch('sys.argv', ['todo', 'complete', task.id]):
            self.cli.run(['complete', task.id])

        captured = capsys.readouterr()
        assert f"Task {task.id} marked as completed" in captured.out

    def test_complete_command_not_found(self, capsys):
        """Test completing a non-existent task shows error."""
        with patch('sys.argv', ['todo', 'complete', 'non-existent-id']):
            try:
                self.cli.run(['complete', 'non-existent-id'])
            except SystemExit:
                pass  # Expected to exit with error

        captured = capsys.readouterr()
        assert "Error:" in captured.err
        assert "not found" in captured.err

    def test_complete_command_empty_id(self, capsys):
        """Test completing a task with empty ID shows error."""
        with patch('sys.argv', ['todo', 'complete']):
            try:
                self.cli.run(['complete'])
            except SystemExit:
                pass  # Expected to exit with error

        captured = capsys.readouterr()
        assert "Error:" in captured.err
        assert "Please provide a task ID" in captured.err

    def test_update_command_success(self, capsys):
        """Test updating a task via CLI command."""
        # Add a task first
        task = self.cli.service.add_task("Original description")

        with patch('sys.argv', ['todo', 'update', task.id, 'Updated', 'description']):
            self.cli.run(['update', task.id, 'Updated', 'description'])

        captured = capsys.readouterr()
        assert f"Task {task.id} updated successfully" in captured.out

    def test_update_command_not_found(self, capsys):
        """Test updating a non-existent task shows error."""
        with patch('sys.argv', ['todo', 'update', 'non-existent-id', 'New', 'description']):
            try:
                self.cli.run(['update', 'non-existent-id', 'New', 'description'])
            except SystemExit:
                pass  # Expected to exit with error

        captured = capsys.readouterr()
        assert "Error:" in captured.err
        assert "not found" in captured.err

    def test_update_command_empty_description(self, capsys):
        """Test updating a task with empty description shows error."""
        # Add a task first
        task = self.cli.service.add_task("Test task")

        with patch('sys.argv', ['todo', 'update', task.id]):
            try:
                self.cli.run(['update', task.id])
            except SystemExit:
                pass  # Expected to exit with error

        captured = capsys.readouterr()
        assert "Error:" in captured.err
        assert "Please provide a new description" in captured.err

    def test_delete_command_success(self, capsys):
        """Test deleting a task via CLI command."""
        # Add a task first
        task = self.cli.service.add_task("Test task")

        with patch('sys.argv', ['todo', 'delete', task.id]):
            self.cli.run(['delete', task.id])

        captured = capsys.readouterr()
        assert f"Task {task.id} deleted successfully" in captured.out

    def test_delete_command_not_found(self, capsys):
        """Test deleting a non-existent task shows error."""
        with patch('sys.argv', ['todo', 'delete', 'non-existent-id']):
            try:
                self.cli.run(['delete', 'non-existent-id'])
            except SystemExit:
                pass  # Expected to exit with error

        captured = capsys.readouterr()
        assert "Error:" in captured.err
        assert "not found" in captured.err

    def test_delete_command_empty_id(self, capsys):
        """Test deleting a task with empty ID shows error."""
        with patch('sys.argv', ['todo', 'delete']):
            try:
                self.cli.run(['delete'])
            except SystemExit:
                pass  # Expected to exit with error

        captured = capsys.readouterr()
        assert "Error:" in captured.err
        assert "Please provide a task ID" in captured.err

    def test_help_command(self, capsys):
        """Test that running with no arguments shows help."""
        with patch('sys.argv', ['todo']):
            self.cli.run([])  # Empty args simulate no command

        captured = capsys.readouterr()
        assert "usage: todo" in captured.out
        assert "Available commands" in captured.out
        assert "add" in captured.out
        assert "list" in captured.out
        assert "complete" in captured.out
        assert "update" in captured.out
        assert "delete" in captured.out


class TestCLIFullWorkflow:
    """Test the complete workflow of adding, listing, updating, and deleting tasks."""

    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.cli = TodoCLI()

    def test_full_todo_workflow(self, capsys):
        """Test the complete workflow: add, list, complete, list, update, delete."""
        # Add multiple tasks
        with patch('sys.argv', ['todo', 'add', 'First', 'task']):
            self.cli.run(['add', 'First', 'task'])
        captured = capsys.readouterr()
        assert "Task added successfully" in captured.out
        task1_id = captured.out.split("ID: ")[1].strip()

        with patch('sys.argv', ['todo', 'add', 'Second', 'task']):
            self.cli.run(['add', 'Second', 'task'])
        captured = capsys.readouterr()
        assert "Task added successfully" in captured.out
        task2_id = captured.out.split("ID: ")[1].strip()

        # List tasks
        with patch('sys.argv', ['todo', 'list']):
            self.cli.run(['list'])
        captured = capsys.readouterr()
        assert task1_id in captured.out
        assert task2_id in captured.out
        assert "First task" in captured.out
        assert "Second task" in captured.out

        # Complete first task
        with patch('sys.argv', ['todo', 'complete', task1_id]):
            self.cli.run(['complete', task1_id])
        captured = capsys.readouterr()
        assert f"Task {task1_id} marked as completed" in captured.out

        # List tasks again - first should be completed
        with patch('sys.argv', ['todo', 'list']):
            self.cli.run(['list'])
        captured = capsys.readouterr()
        assert "✓" in captured.out  # Completed status indicator

        # Update second task
        with patch('sys.argv', ['todo', 'update', task2_id, 'Updated', 'second', 'task']):
            self.cli.run(['update', task2_id, 'Updated', 'second', 'task'])
        captured = capsys.readouterr()
        assert f"Task {task2_id} updated successfully" in captured.out

        # Delete first task
        with patch('sys.argv', ['todo', 'delete', task1_id]):
            self.cli.run(['delete', task1_id])
        captured = capsys.readouterr()
        assert f"Task {task1_id} deleted successfully" in captured.out

        # List tasks - only second task should remain
        with patch('sys.argv', ['todo', 'list']):
            self.cli.run(['list'])
        captured = capsys.readouterr()
        assert task1_id not in captured.out
        assert task2_id in captured.out
        assert "Updated second task" in captured.out