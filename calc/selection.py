import random


def partition(values, left, right, rng):
    """Разделяет массив относительно опорного элемента и возвращает его индекс."""
    q = rng.randint(left, right)
    values[q], values[right] = values[right], values[q]

    pivot = values[right]
    i = left

    for j in range(left, right):
        if values[j] <= pivot:
            values[i], values[j] = values[j], values[i]
            i += 1

    values[i], values[right] = values[right], values[i]

    return i


def statistic(values, k, seed=None):
    """Возвращает k-ю порядковую статистику без полной сортировки массива."""
    if not isinstance(k, int) or isinstance(k, bool):
        raise ValueError("номер статистики должен быть целым числом")

    if not 1 <= k <= len(values):
        raise ValueError("номер статистики вне допустимого диапазона")

    rng = random.Random(seed)

    target = k - 1
    left = 0
    right = len(values) - 1

    while left < right:
        p = partition(values, left, right, rng)

        if target == p:
            return values[p]

        if target < p:
            right = p - 1
        else:
            left = p + 1

    return values[left]