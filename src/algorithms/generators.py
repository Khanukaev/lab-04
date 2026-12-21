from random import Random


def random_list(length: int, seed=None):
    res = []
    rng = Random(seed)
    for _ in range(length):
        res.append(rng.randint(-100, 100))
    return res


def sorted_list(length: int):
    return list(range(length))


def reversed_sorted_list(length: int):
    res = list(range(length))
    res.reverse()
    return res


def almost_sorted_list(length: int, seed=None):
    res = list(range(length))
    rng = Random(seed)

    if length > 1:
        i = rng.randint(0, length - 2)
        res[i], res[i + 1] = res[i + 1], res[i]

    return res


def duplicates_list(length: int, seed=None):
    res = []
    rng = Random(seed)

    for _ in range(length):
        res.append(rng.randint(1, 3))

    return res
