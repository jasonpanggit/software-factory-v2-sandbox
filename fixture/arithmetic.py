"""Small arithmetic functions for the sandbox fixture."""


def add(a: int, b: int) -> int:
    return a + b


def multiply(a: int, b: int) -> int:
    return a * b


def subtract(a: int, b: int) -> int:
    return a - b


def absolute_difference(a: int, b: int) -> int:
    return abs(a - b)


def clamp(value: int, lower: int, upper: int) -> int:
    if lower > upper:
        raise ValueError("lower bound must not exceed upper bound")
    return min(max(value, lower), upper)


def sign(value: int) -> int:
    if value < 0:
        return -1
    if value > 0:
        return 1
    return 0


def is_even(value: int) -> bool:
    return value % 2 == 0


def is_odd(value: int) -> bool:
    return not is_even(value)


def is_multiple(value: int, divisor: int) -> bool:
    if divisor == 0:
        raise ValueError("divisor must not be zero")
    return value % divisor == 0


def square(value: int) -> int:
    return value * value
