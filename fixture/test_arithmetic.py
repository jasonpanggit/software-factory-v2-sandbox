import unittest

from arithmetic import (
    absolute_difference,
    add,
    clamp,
    is_even,
    is_multiple,
    is_odd,
    multiply,
    sign,
    square,
    subtract,
)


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


class AbsoluteDifferenceTests(unittest.TestCase):
    def test_is_independent_of_operand_order(self):
        self.assertEqual(absolute_difference(8, 3), 5)
        self.assertEqual(absolute_difference(3, 8), 5)

    def test_equal_operands_return_zero(self):
        self.assertEqual(absolute_difference(4, 4), 0)

    def test_handles_negative_operands(self):
        self.assertEqual(absolute_difference(-2, -7), 5)
        self.assertEqual(absolute_difference(-2, 3), 5)


class ClampTests(unittest.TestCase):
    def test_clamps_to_inclusive_bounds(self):
        for value, expected in ((-4, -2), (-2, -2), (0, 0), (3, 3), (5, 3)):
            with self.subTest(value=value):
                self.assertEqual(clamp(value, -2, 3), expected)

    def test_returns_shared_bound_when_bounds_are_equal(self):
        for value in (1, 2, 3):
            with self.subTest(value=value):
                self.assertEqual(clamp(value, 2, 2), 2)

    def test_rejects_reversed_bounds(self):
        for value in (-4, 0, 5):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    clamp(value, 3, -2)


class SignTests(unittest.TestCase):
    def test_returns_sign_of_integer(self):
        for value, expected in ((-7, -1), (0, 0), (7, 1)):
            with self.subTest(value=value):
                self.assertEqual(sign(value), expected)


class IsEvenTests(unittest.TestCase):
    def test_returns_boolean_parity_for_integers(self):
        for value, expected in ((0, True), (4, True), (3, False), (-4, True), (-3, False)):
            with self.subTest(value=value):
                self.assertIs(is_even(value), expected)


class IsOddTests(unittest.TestCase):
    def test_returns_boolean_parity_for_integers(self):
        for value, expected in ((0, False), (4, False), (3, True), (-4, False), (-3, True)):
            with self.subTest(value=value):
                self.assertIs(is_odd(value), expected)


class IsMultipleTests(unittest.TestCase):
    def test_returns_true_for_exact_multiple(self):
        self.assertIs(is_multiple(12, 3), True)

    def test_returns_false_for_non_multiple(self):
        self.assertIs(is_multiple(10, 3), False)

    def test_handles_negative_operands(self):
        self.assertIs(is_multiple(-12, 3), True)
        self.assertIs(is_multiple(12, -3), True)
        self.assertIs(is_multiple(-12, -3), True)
        self.assertIs(is_multiple(-10, 3), False)

    def test_zero_is_multiple_of_nonzero_divisor(self):
        self.assertIs(is_multiple(0, -3), True)

    def test_rejects_zero_divisor(self):
        with self.assertRaises(ValueError):
            is_multiple(0, 0)


class SquareTests(unittest.TestCase):
    def test_squares_positive_negative_and_zero_integers(self):
        for value, expected in ((3, 9), (-4, 16), (0, 0)):
            with self.subTest(value=value):
                self.assertEqual(square(value), expected)


if __name__ == "__main__":
    unittest.main()
