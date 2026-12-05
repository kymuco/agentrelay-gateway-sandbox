import unittest

from gateway_fixture import add


class GatewayFixtureTests(unittest.TestCase):
    def test_positive(self):
        self.assertEqual(add(2, 3), 5)

    def test_mixed_sign(self):
        self.assertEqual(add(-2, 2), 0)

    def test_zero(self):
        self.assertEqual(add(0, 0), 0)


if __name__ == "__main__":
    unittest.main()
