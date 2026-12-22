import unittest

from arithmetic import add, clamp, multiply, subtract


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


class ClampTests(unittest.TestCase):
    def test_clamps_values_outside_the_range(self):
        self.assertEqual(clamp(-4, -2, 3), -2)
        self.assertEqual(clamp(5, -2, 3), 3)

    def test_preserves_values_in_the_inclusive_range(self):
        self.assertEqual(clamp(0, -2, 3), 0)
        self.assertEqual(clamp(-2, -2, 3), -2)
        self.assertEqual(clamp(3, -2, 3), 3)

    def test_returns_the_common_bound_when_bounds_are_equal(self):
        self.assertEqual(clamp(1, 2, 2), 2)
        self.assertEqual(clamp(2, 2, 2), 2)
        self.assertEqual(clamp(3, 2, 2), 2)

    def test_rejects_reversed_bounds(self):
        with self.assertRaises(ValueError):
            clamp(0, 3, -2)


if __name__ == "__main__":
    unittest.main()
