from .generators import *
from .power import iter_power, recursive_power
from .queue import Queue
from .sorting import insertion_sort, quick_sort


def main():
    print(iter_power(2, 10))
    print(recursive_power(2, 10))

    print(insertion_sort([5, 2, 1, 4]))
    print(quick_sort([5, 2, 1, 4]))

    queue = Queue()
    queue.put(10)
    queue.put(20)
    print(queue.get_item())
    print(queue.del_item())
    print(len(queue))
    print(bool(queue))

    print(random_list(5, 29))
    print(sorted_list(5))
    print(reversed_sorted_list(5))
    print(almost_sorted_list(10, 29))
    print(duplicates_list(10, 29))


if __name__ == "__main__":
    main()
