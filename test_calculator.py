import unittest

from calculator import addition, multiplication


class TestCalculator(unittest.TestCase):

    def test_addition(self):
        self.assertEqual(addition(5, 3), 8)

    def test_negative(self):
        self.assertEqual(addition(-2, 2), 0)

    def test_multiplication(self):
        self.assertEqual(multiplication(4, 3), 12)

     
    def test_multiplication_zero(self):
        self.assertEqual(multiplication(5, 0), 0)



if __name__ == "__main__":
    unittest.main()