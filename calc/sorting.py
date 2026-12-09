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


def selection_sort(values, descending=False):
    """Сортировка выбором. Изменяет переданный список, возвращает None."""
    n = len(values)
    for i in range(n - 1):                    # место, которое заполняем: i от 0 до n - 2
        best = i                              # индекс лучшего элемента среди оставшихся
        for j in range(i + 1, n):             # ищем лучший в хвосте: j от i + 1 до n - 1
            if out_of_order(values[best], values[j], descending):
                best = j
        # ставим найденный элемент на место i
        values[i], values[best] = values[best], values[i]


def insertion_sort(values, descending=False):
    """Сортировка вставками. Изменяет переданный список, возвращает None."""
    n = len(values)
    for i in range(1, n):                     # i от 1 до n - 1: начало уже упорядочено
        current = values[i]                   # элемент, который вставляем
        j = i
        # сдвигаем вправо всё, что должно стоять после current
        while j > 0 and out_of_order(values[j - 1], current, descending):
            values[j] = values[j - 1]
            j = j - 1
        values[j] = current                   # вставляем на освободившееся место


def counting_sort(values, descending=False):
    """Сортировка подсчётом. Изменяет переданный список, возвращает None."""
    # счётчик для каждого возможного значения от MIN_VALUE до MAX_VALUE
    counts = [0] * (MAX_VALUE - MIN_VALUE + 1)
    for value in values:
        counts[value - MIN_VALUE] += 1        # номер счётчика = значение - MIN_VALUE
    indexes = list(range(len(counts)))        # номера счётчиков от 0 до последнего
    if descending:
        indexes.reverse()                     # по убыванию — обходим с конца
    k = 0                                     # куда записывать следующий элемент
    for index in indexes:
        for _ in range(counts[index]):        # значение встречалось counts[index] раз
            values[k] = index + MIN_VALUE
            k = k + 1


# Таблица сортировок: имя метода из командной строки -> функция сортировки
METHODS = {
    "bubble": bubble_sort,
    "selection": selection_sort,
    "insertion": insertion_sort,
    "counting": counting_sort,
}
