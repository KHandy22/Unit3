import unittest
import task  # Task 4

class TestTask4(unittest.TestCase):
    def test_fstring_function(self):
        # Verify variables exist
        self.assertTrue(hasattr(task, "e1Grade"))
        self.assertTrue(hasattr(task, "s1Grade"))

        e1 = getattr(task, "e1Grade")
        s1 = getattr(task, "s1Grade")

        # Call the function and capture output using contextlib.redirect_stdout
        from io import StringIO
        import contextlib

        captured = StringIO()
        with contextlib.redirect_stdout(captured):
            task.midterm_message()

        output = captured.getvalue().strip()
        expected_output = f"You will need to score {e1} on the Midterm to earn {s1} this semester."
        self.assertEqual(output, expected_output)

if __name__ == "__main__":
    unittest.main()
