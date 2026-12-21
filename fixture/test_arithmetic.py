import unittest

from arithmetic import add


class AddTests(unittest.TestCase):
    def test_adds_positive_and_negative_integers(self):
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(-2, 3), 1)

    def test_adds_zero(self):
        self.assertEqual(add(0, 0), 0)


if __name__ == "__main__":
    unittest.main()
