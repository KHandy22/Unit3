import unittest
import task  # student's Task 2: task.py

class TestTask2(unittest.TestCase):
    def test_s1Grade_defined(self):
        # Check that the required variable exists
        self.assertTrue(hasattr(task, "s1Grade"), msg="You must define a variable named 's1Grade'.")
        # Check that it is an integer
        self.assertIsInstance(getattr(task, "s1Grade"), int, msg="'s1Grade' must be an integer.")

if __name__ == "__main__":
    unittest.main()
