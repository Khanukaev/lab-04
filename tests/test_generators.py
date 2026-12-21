import unittest

from src.algorithms.generators import *


class TestGenerators(unittest.TestCase):
    def test_seed(self):
        for func in [random_list, almost_sorted_list, duplicates_list]:
            self.assertEqual(func(100, 29), func(100, 29))

        self.assertNotEqual(random_list(100, 29), random_list(100, 30))

    def test_length(self):
        for func in [
            random_list,
            sorted_list,
            reversed_sorted_list,
            almost_sorted_list,
            duplicates_list,
        ]:
            self.assertEqual(len(func(10)), 10)
            self.assertEqual(func(0), [])

    def test_sorted(self):
        self.assertEqual(sorted_list(5), [0, 1, 2, 3, 4])
        self.assertEqual(reversed_sorted_list(5), [4, 3, 2, 1, 0])

    def test_almost_sorted(self):
        self.assertEqual(sorted(almost_sorted_list(5, 29)), list(range(5)))

    def test_duplicates(self):
        self.assertLessEqual(len(set(duplicates_list(100, 29))), 3)
