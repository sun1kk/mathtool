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


def before(a, b, descending):
    """True, если a должно стоять раньше b в результате (сравнение строгое).

    Это функция out_of_order из работы № 3 с переставленными аргументами.
    """
    return out_of_order(b, a, descending)


def quick_range(values, left, right, descending):
    """Упорядочивает часть values[left..right] (обе границы включены)."""
    while left < right:                       # в части больше одного элемента
        pivot = values[(left + right) // 2]   # опорное ЗНАЧЕНИЕ из середины части
        i = left
        j = right
        while i <= j:                         # двигаем индексы навстречу друг другу
            while before(values[i], pivot, descending):
                i += 1                        # слева уже на своём месте
            while before(pivot, values[j], descending):
                j -= 1                        # справа уже на своём месте
            if i <= j:
                # оба элемента не с той стороны опорного — меняем их местами
                values[i], values[j] = values[j], values[i]
                i += 1
                j -= 1
        # теперь части left..j и i..right упорядочиваются отдельно:
        # меньшая — рекурсивным вызовом, большая — следующим проходом цикла while
        if j - left < right - i:
            quick_range(values, left, j, descending)
            left = i
        else:
            quick_range(values, i, right, descending)
            right = j


def quick(values, descending=False):
    """Быстрая сортировка Хоара. Изменяет переданный список, возвращает None."""
    quick_range(values, 0, len(values) - 1, descending)


def merge_halves(values, left, middle, right, descending):
    """Сливает упорядоченные части values[left..middle] и values[middle+1..right]."""
    result = []                               # временный список для слияния
    i = left                                  # текущий элемент левой части
    j = middle + 1                            # текущий элемент правой части
    while i <= middle and j <= right:
        if before(values[j], values[i], descending):
            result.append(values[j])          # правый должен стоять раньше
            j += 1
        else:
            result.append(values[i])          # при равных первым берётся левый
            i += 1
    result.extend(values[i:middle + 1])       # остаток левой части (может быть пуст)
    result.extend(values[j:right + 1])        # остаток правой части (может быть пуст)
    values[left:right + 1] = result           # возвращаем слитую часть на место


def merge_range(values, left, right, descending):
    """Упорядочивает часть values[left..right] слиянием (границы включены)."""
    if left >= right:                         # один элемент или пусто — уже упорядочено
        return
    middle = (left + right) // 2
    merge_range(values, left, middle, descending)        # левая половина
    merge_range(values, middle + 1, right, descending)   # правая половина
    merge_halves(values, left, middle, right, descending)


def merge(values, descending=False):
    """Сортировка слиянием. Изменяет переданный список, возвращает None."""
    merge_range(values, 0, len(values) - 1, descending)


def sift_down(values, i, size, descending):
    """Просеивает элемент i вниз по куче из первых size элементов списка."""
    while True:
        chosen = i                            # кто должен быть наверху: i или его дети
        for c in [2 * i + 1, 2 * i + 2]:      # индексы дочерних узлов
            if c < size:                      # ребёнок есть в рабочей части кучи
                if before(values[chosen], values[c], descending):
                    chosen = c
        if chosen == i:                       # i уже на своём месте
            return
        values[i], values[chosen] = values[chosen], values[i]
        i = chosen                            # продолжаем просеивать ниже


def heap(values, descending=False):
    """Пирамидальная сортировка. Изменяет переданный список, возвращает None.

    По возрастанию строится максимальная куча, по убыванию — минимальная.
    """
    n = len(values)
    for i in range(n // 2 - 1, -1, -1):       # построение кучи: i от n // 2 - 1 до 0
        sift_down(values, i, n, descending)
    for end in range(n - 1, 0, -1):           # end от n - 1 до 1
        values[0], values[end] = values[end], values[0]   # вершину кучи — в конец
        sift_down(values, 0, end, descending)  # элемент end больше не в куче


# Таблица сортировок: имя метода из командной строки -> функция сортировки
METHODS = {
    "bubble": bubble_sort,
    "selection": selection_sort,
    "insertion": insertion_sort,
    "counting": counting_sort,
    "quick": quick,
    "merge": merge,
    "heap": heap,
}
