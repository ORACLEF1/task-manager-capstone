import unittest
from manager import TaskManager
from models import BaseTask, UrgentTask


class TestTaskManager(unittest.TestCase):
    def setUp(self):
        self.manager = TaskManager()

    def test_add_and_complete_task(self):
        task = BaseTask("Submit repo", "2026-12-15")
        self.manager.add_task(task)
        self.manager.complete_task(0)
        self.assertTrue(task.completed)
        self.assertIn("[DONE]", self.manager.list_tasks()[0])

    def test_polymorphic_priority_label(self):
        urgent = UrgentTask("Security patch", "2026-12-07", "sec@example.com")
        self.manager.add_task(urgent)
        self.assertIn("URGENT -> sec@example.com", self.manager.list_tasks()[0])

    def test_invalid_date_raises_value_error(self):
        with self.assertRaises(ValueError):
            BaseTask("Bad date", "15-12-2026")

    def test_invalid_index_raises_index_error(self):
        with self.assertRaises(IndexError):
            self.manager.complete_task(99)


if __name__ == "__main__":
    unittest.main()