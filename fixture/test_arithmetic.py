import unittest

from arithmetic import add, multiply


class AddTests(unittest.TestCase):
    def test_adds_positive_and_negative_integers(self):
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(-2, 3), 1)

    def test_adds_zero(self):
        self.assertEqual(add(0, 0), 0)


class MultiplyTests(unittest.TestCase):
    def test_multiplies_positive_integers(self):
        self.assertEqual(multiply(2, 3), 6)

    def test_multiplies_by_zero(self):
        self.assertEqual(multiply(8, 0), 0)

    def test_multiplies_negative_and_positive_integers(self):
        self.assertEqual(multiply(-2, 3), -6)

    def test_multiplies_two_negative_integers(self):
        self.assertEqual(multiply(-2, -3), 6)


if __name__ == "__main__":
    unittest.main()
