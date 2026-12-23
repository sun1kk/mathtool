"""Модульные тесты сортировок из METHODS (calc/sorting.py)."""

import unittest

from calc.sorting import METHODS


class SortingTests(unittest.TestCase):
    """Каждый метод в обоих направлениях на небольших списках."""

    CASES = [
        [3, 1, 3, 2, 1],        # повторы
        [7],                    # один элемент
        [1, 2, 3, 4, 5],        # готовый порядок
        [5, 4, 3, 2, 1],        # обратный порядок
        [0, -100, 100, -5, 5],  # отрицательные и граничные значения
    ]

    def test_all_methods(self):
        for name, method in METHODS.items():
            for descending in (False, True):
                for original in self.CASES:
                    with self.subTest(method=name, descending=descending, values=original):
                        values = original[:]
                        result = method(values, descending)
                        self.assertIsNone(result)
                        self.assertEqual(values, sorted(original, reverse=descending))


if __name__ == "__main__":
    unittest.main()
