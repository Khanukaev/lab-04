import unittest

from src.algorithms.power import iter_power, recursive_power


class TestPower(unittest.TestCase):
    def test_power(self):
        for func in [iter_power, recursive_power]:
            self.assertEqual(func(2, 10), 1024)
            self.assertEqual(func(5, 0), 1)
            self.assertEqual(func(-2, 3), -8)
            self.assertEqual(func(0, 5), 0)

    def test_negative_power(self):
        for func in [iter_power, recursive_power]:
            with self.assertRaises(ValueError):
                func(2, -1)
