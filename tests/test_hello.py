# tests/test_hello.py

import unittest
from app.hello import greet

class TestHello(unittest.TestCase):
    def test_greet(self):
        """
        Test the greet function with a sample name
        """
        self.assertEqual(greet("Emon"), "Hello, Emon!")
        self.assertEqual(greet("Python"), "Hello, Python!")

if __name__ == "__main__":
    unittest.main()
