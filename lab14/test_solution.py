import unittest
from solution import is_even


class EvenTests(unittest.TestCase):

    def test_positive_even(self):
        self.assertEqual(is_even(4), True)

    def test_odd(self):
        self.assertEqual(is_even(7), False)

    def test_zero(self):
        self.assertEqual(is_even(0), True)

    def test_negative_even(self):
        self.assertEqual(is_even(-6), True)

    def test_negative_odd(self):
        self.assertEqual(is_even(-3), False)

    def test_invalid(self):
        with self.assertRaises(ValueError):
            is_even(2.5)


if __name__ == "__main__":
    unittest.main()
