import unittest

from gateway_fixture import add
from pa01_clamp import clamp
from pa01_squares import sum_squares


class GatewayFixtureTests(unittest.TestCase):
    def test_positive(self):
        self.assertEqual(add(2, 3), 5)

    def test_mixed_sign(self):
        self.assertEqual(add(-2, 2), 0)

    def test_zero(self):
        self.assertEqual(add(0, 0), 0)


class ClampTests(unittest.TestCase):
    def test_bounds(self):
        for value, expected in ((-3, 0), (0, 0), (5, 5), (10, 10), (11, 10)):
            with self.subTest(value=value):
                self.assertEqual(clamp(value, 0, 10), expected)

    def test_equal_bounds(self):
        self.assertEqual(clamp(99, 4, 4), 4)

    def test_invalid_bounds(self):
        with self.assertRaises(ValueError):
            clamp(1, 3, 2)


class SumSquaresTests(unittest.TestCase):
    def test_values(self):
        self.assertEqual(sum_squares([-2, 0, 3]), 13)

    def test_empty(self):
        self.assertEqual(sum_squares([]), 0)

    def test_iterator(self):
        self.assertEqual(sum_squares(iter([1, 2, 3])), 14)


def load_tests(loader, tests, pattern):
    from factory10_defect_checks import isolated_suite
    tests.addTests(isolated_suite(loader))
    return tests


if __name__ == "__main__":
    unittest.main()
