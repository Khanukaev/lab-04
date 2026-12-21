import csv
from time import perf_counter

from src.algorithms.generators import *
from src.algorithms.sorting import insertion_sort, quick_sort


def measure_time(sort_func, arr):
    total = 0

    for _ in range(5):
        copy_arr = arr.copy()

        start = perf_counter()
        sort_func(copy_arr)
        total += perf_counter() - start

    return total / 5


with open("results.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["algorithm", "type", "size", "time"])

    for size in [100, 1000, 10000]:
        datasets = {
            "random": random_list(size, 29),
            "sorted": sorted_list(size),
            "reversed": reversed_sorted_list(size),
            "almost_sorted": almost_sorted_list(size, 29),
            "duplicates": duplicates_list(size, 29),
        }

        for name, arr in datasets.items():
            for sort in [insertion_sort, quick_sort]:
                time = measure_time(sort, arr)
                writer.writerow([sort.__name__, name, size, time])
