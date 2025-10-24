import unittest
from task import n1Grade, n2Grade


class TestGrades(unittest.TestCase):
   def test_n1Grade_integer(self):
       self.assertIsInstance(n1Grade, int, "n1Grade must be an integer")


   def test_n2Grade_integer(self):
       self.assertIsInstance(n2Grade, int, "n2Grade must be an integer")


if __name__ == "__main__":
   unittest.main()