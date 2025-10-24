import unittest
import task




class TestE1Grade(unittest.TestCase):
   def test_e1Grade_calculation(self):
       # Make sure n1Grade and n2Grade exist
       self.assertTrue(hasattr(task, "n1Grade"), "n1Grade must be defined")
       self.assertTrue(hasattr(task, "n2Grade"), "n2Grade must be defined")
       self.assertIsInstance(task.n1Grade, int, "n1Grade must be an integer")
       self.assertIsInstance(task.n2Grade, int, "n2Grade must be an integer")


       # Find student variable from Task 2 (exclude n1Grade, n2Grade, e1Grade)
       student_vars = {k: v for k, v in vars(task).items()
                       if not k.startswith("__") and k not in ("n1Grade", "n2Grade", "e1Grade")}
       self.assertTrue(student_vars, "You must define your semester goal variable")
       # Take the first variable as the student’s chosen variable
       stuVar_name, stuVar_value = next(iter(student_vars.items()))
       self.assertIsInstance(stuVar_value, int, f"{stuVar_name} must be an integer")


       # Check e1Grade exists
       self.assertTrue(hasattr(task, "e1Grade"), "e1Grade must be defined")


       # Verify calculation
       expected = 5 * stuVar_value - 2 * (task.n1Grade + task.n2Grade)
       self.assertEqual(task.e1Grade, expected, "e1Grade calculation is incorrect")




if __name__ == "__main__":
   unittest.main()