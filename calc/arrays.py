"""Массивы целых чисел: константы, генерация, проверка данных, двоичный поиск."""

import random

MIN_VALUE = -100       # наименьшее допустимое значение элемента
MAX_VALUE = 100        # наибольшее допустимое значение элемента
MAX_COUNT = 1_000_000  # наибольшее количество элементов
MAX_SEARCH = 1000      # наибольший модуль искомого значения

def check_array(values):
    """Проверяет количество и диапазон элементов. При ошибке возбуждает ValueError."""
    if not 1 <= len(values) <= MAX_COUNT:
        raise ValueError(f"количество элементов вне диапазона 1..{MAX_COUNT}")
    for value in values:
        if not MIN_VALUE <= value <= MAX_VALUE:
            raise ValueError(f"значение {value} вне диапазона {MIN_VALUE}..{MAX_VALUE}")


def check_fill_params(count, low, high):
    """Проверяет параметры генерации. При ошибке возбуждает ValueError."""
    if not 1 <= count <= MAX_COUNT:
        raise ValueError(f"количество элементов вне диапазона 1..{MAX_COUNT}")
    if not (MIN_VALUE <= low <= MAX_VALUE and MIN_VALUE <= high <= MAX_VALUE):
        raise ValueError(f"границы значений вне диапазона {MIN_VALUE}..{MAX_VALUE}")
    if low > high:
        raise ValueError("нижняя граница больше верхней")


def fill(count, low=MIN_VALUE, high=MAX_VALUE, seed=None):
    """Возвращает список из count случайных целых чисел от low до high включительно."""
    random.seed(seed)                            # одинаковый seed — одинаковый список
    values = []
    for _ in range(count):
        values.append(random.randint(low, high))  # randint включает обе границы
    return values
