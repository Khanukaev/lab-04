def insertion_sort(arr: list) -> list:
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key
    result = arr
    return result


def quick_sort(arr: list) -> list:
    if len(arr) <= 1:
        return arr

    piv = arr[len(arr) // 2]

    left = [x for x in arr if x < piv]
    middle = [x for x in arr if x == piv]
    right = [x for x in arr if x > piv]

    return quick_sort(left) + middle + quick_sort(right)
