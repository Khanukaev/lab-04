import unittest

from src.algorithms.generators import random_list
from src.algorithms.sorting import insertion_sort, quick_sort


class TestSorting(unittest.TestCase):
    def test_sorting(self):
        arrays = [
            [],
            [5],
            [1, 2, 3],
            [3, 2, 1],
            [2, 2, 1, 1],
            [-3, 5, -1, 0],
            random_list(100, 29),
        ]

        for sort in [insertion_sort, quick_sort]:
            for arr in arrays:
                self.assertEqual(sort(arr.copy()), sorted(arr))

    def test_quick_sort_original(self):
        arr = [3, 1, 2]
        quick_sort(arr)
        self.assertEqual(arr, [3, 1, 2])
