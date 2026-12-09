"""Массивы целых чисел: константы, генерация, проверка данных, двоичный поиск."""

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
