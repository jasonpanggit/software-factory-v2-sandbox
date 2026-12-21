import unittest

from arithmetic import add, multiply, subtract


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
        self.assertEqual(multiply(7, 0), 0)

    def test_multiplies_negative_integers(self):
        self.assertEqual(multiply(-2, 3), -6)
        self.assertEqual(multiply(-2, -3), 6)


class SubtractTests(unittest.TestCase):
    def test_subtracts_positive_integers_in_operand_order(self):
        self.assertEqual(subtract(8, 3), 5)
        self.assertEqual(subtract(3, 8), -5)

    def test_subtracts_negative_integers(self):
        self.assertEqual(subtract(-2, 3), -5)
        self.assertEqual(subtract(-2, -3), 1)

    def test_subtracts_zero(self):
        self.assertEqual(subtract(8, 0), 8)
        self.assertEqual(subtract(0, 8), -8)
        self.assertEqual(subtract(0, 0), 0)


if __name__ == "__main__":
    unittest.main()
