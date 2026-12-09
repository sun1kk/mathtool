"""Сортировки списка целых чисел и таблица METHODS."""

from calc.arrays import MIN_VALUE, MAX_VALUE


def out_of_order(a, b, descending):
    """True, если a и b стоят не в нужном порядке (с учётом направления)."""
    if descending:
        return a < b       # по убыванию: меньший не должен стоять раньше
    return a > b           # по возрастанию: больший не должен стоять раньше


def bubble_sort(values, descending=False):
    """Сортировка пузырьком. Изменяет переданный список, возвращает None."""
    n = len(values)
    for i in range(n - 1):                    # проходы: i от 0 до n - 2
        swapped = False                       # были ли обмены за проход
        for j in range(n - 1 - i):            # соседние пары: j от 0 до n - 2 - i
            if out_of_order(values[j], values[j + 1], descending):
                # меняем соседей местами
                values[j], values[j + 1] = values[j + 1], values[j]
                swapped = True
        if not swapped:                       # обменов не было — список уже упорядочен
            break


# Таблица сортировок: имя метода из командной строки -> функция сортировки
METHODS = {
    "bubble": bubble_sort,
}
