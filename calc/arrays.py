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


def shuffle(values, seed=None):
    """Перемешивание Фишера–Йетса. Изменяет список на месте, возвращает None.

    Пустой список допустим: перемешивать нечего.
    """
    rng = random.Random(seed)                 # свой генератор, один на вызов
    for i in range(len(values) - 1, 0, -1):   # i от n - 1 до 1 включительно
        j = rng.randint(0, i)                 # j из ещё не закреплённой части 0..i
        values[i], values[j] = values[j], values[i]

def check_search_value(value):
    """Проверяет искомое значение. При ошибке возбуждает ValueError."""
    if abs(value) > MAX_SEARCH:
        raise ValueError(f"искомое значение по модулю больше {MAX_SEARCH}")


def check_ascending(values):
    """Проверяет, что каждый элемент не больше следующего. Иначе ValueError."""
    for i in range(len(values) - 1):
        if values[i] > values[i + 1]:
            raise ValueError("массив не упорядочен по возрастанию")


def binary_search(values, target):
    """Двоичный поиск в списке по возрастанию. Возвращает индекс с нуля или None."""
    left = 0
    right = len(values) - 1
    while left <= right:                      # пока границы не сошлись
        middle = (left + right) // 2          # середина отрезка поиска
        if values[middle] == target:
            return middle                     # нашли
        if values[middle] < target:
            left = middle + 1                 # искомое правее середины
        else:
            right = middle - 1                # искомое левее середины
    return None                               # не нашли
