def iter_power(num: int, power: int) -> int:
    if power < 0:
        raise ValueError
    if num == 1 or power == 0:
        return 1

    res = 1
    while power > 0:
        if power % 2 == 1:
            res *= num

        num *= num
        power //= 2
    return res


def recursive_power(num: int, power: int) -> int:
    if power < 0:
        raise ValueError
    if power == 0:
        return 1

    half = recursive_power(num, power // 2)

    if power % 2 == 0:
        return half * half

    return half * half * num
