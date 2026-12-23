"""Поиск k-й порядковой статистики: разбиение Ломуто и quickselect."""

import random


def partition(values, left, right, rng):
    """Разбиение Ломуто части values[left..right] (обе границы включены).

    rng — готовый генератор случайных чисел. Возвращает окончательную позицию
    опорного элемента: слева от неё значения не больше опорного, справа — больше.
    """
    q = rng.randint(left, right)              # случайный индекс опорного элемента
    values[q], values[right] = values[right], values[q]   # опорный — в конец части
    pivot = values[right]
    i = left                                  # сюда ставится следующее значение <= опорного
    for j in range(left, right):              # j от left до right - 1 включительно
        if values[j] <= pivot:
            values[i], values[j] = values[j], values[i]
            i += 1
    values[i], values[right] = values[right], values[i]   # опорный — на своё место
    return i


def statistic(values, k, seed=None):
    """Возвращает k-ю порядковую статистику values (k начинается с 1).

    Значение — то, что стояло бы на месте k после сортировки по возрастанию.
    Порядок элементов values при поиске меняется. Полная сортировка не выполняется.
    Пустой список или недопустимый k вызывают ValueError.
    """
    if len(values) == 0:
        raise ValueError("массив пуст")
    if isinstance(k, bool) or not isinstance(k, int):
        raise ValueError("номер статистики должен быть целым числом")
    if not 1 <= k <= len(values):
        raise ValueError(f"номер статистики вне диапазона 1..{len(values)}")

    rng = random.Random(seed)                 # свой генератор, один на вызов
    target = k - 1                            # нужный индекс (индексы в Python с 0)
    left = 0
    right = len(values) - 1
    while left < right:                       # вариант с циклом: стек не растёт
        p = partition(values, left, right, rng)
        if target == p:                       # опорный встал ровно на нужное место
            return values[p]
        if target < p:
            right = p - 1                     # ищем только в левой части
        else:
            left = p + 1                      # ищем только в правой части
    return values[left]                       # в части остался один элемент
