"""Модульные тесты поиска порядковой статистики (calc/selection.py)."""

import random
import unittest

from calc.selection import partition, statistic


class StatisticTests(unittest.TestCase):
    """Тесты функции statistic и разбиения Ломуто."""

    def test_duplicates(self):
        values = [5, 2, 2, 9]
        self.assertEqual(statistic(values, 2, seed=1), 2)

    def test_invalid_rank(self):
        with self.assertRaises(ValueError):
            statistic([1, 2, 3], 0)

    def test_example_first_middle_last(self):
        # массив из selection.txt: k = 1, промежуточное k = 4 и k = len(values)
        original = [12, 71, 35, 80, 61, 50, 87, 11, 20]
        for k, expected in [(1, 11), (4, 35), (9, 87)]:
            with self.subTest(k=k):
                values = original[:]
                self.assertEqual(statistic(values, k, seed=1), expected)

    def test_one_element(self):
        self.assertEqual(statistic([42], 1, seed=1), 42)

    def test_small_arrays(self):
        # 2–5 элементов
        cases = [[2, 1], [3, -1, 2], [4, 1, 3, 2], [5, -1, 4, 0, 2]]
        for original in cases:
            for k in range(1, len(original) + 1):
                with self.subTest(values=original, k=k):
                    values = original[:]
                    result = statistic(values, k, seed=1)
                    self.assertEqual(result, sorted(original)[k - 1])

    def test_sorted_and_reversed(self):
        for original in ([1, 2, 3, 4, 5, 6], [6, 5, 4, 3, 2, 1]):
            for k in range(1, len(original) + 1):
                with self.subTest(values=original, k=k):
                    values = original[:]
                    self.assertEqual(statistic(values, k, seed=2), k)

    def test_negative_values(self):
        original = [-5, -100, -1, -50, -3]
        for k in range(1, len(original) + 1):
            with self.subTest(k=k):
                values = original[:]
                self.assertEqual(statistic(values, k, seed=3), sorted(original)[k - 1])

    def test_repeats_and_equal_values(self):
        for original in ([3, 1, 3, 2, 1, 3], [7, 7, 7, 7, 7]):
            for k in range(1, len(original) + 1):
                with self.subTest(values=original, k=k):
                    values = original[:]
                    self.assertEqual(statistic(values, k, seed=4), sorted(original)[k - 1])

    def test_errors(self):
        cases = [([], 1), ([1, 2, 3], 0), ([1, 2, 3], -1), ([1, 2, 3], 4),
                 ([1, 2, 3], 1.5), ([1, 2, 3], True)]
        for values, k in cases:
            with self.subTest(values=values, k=k):
                with self.assertRaises(ValueError):
                    statistic(values, k)

    def test_all_ranks(self):
        original = [5, -1, 2, 2]
        expected = sorted(original)
        for k in range(1, len(original) + 1):
            with self.subTest(k=k):
                values = original[:]
                result = statistic(values, k, seed=1)
                self.assertEqual(result, expected[k - 1])
                self.assertEqual(sorted(values), expected)

    def test_all_ranks_several_arrays_and_seeds(self):
        arrays = [[9, 4, 7, 1, 8], [0, -2, 0, 5, -2, 3], [100, -100, 50, -50, 0, 25, -25]]
        for original in arrays:
            for seed in (1, 2, 3, 42):
                for k in range(1, len(original) + 1):
                    with self.subTest(values=original, seed=seed, k=k):
                        values = original[:]
                        result = statistic(values, k, seed=seed)
                        self.assertEqual(result, sorted(original)[k - 1])
                        # состав списка сохраняется, полного упорядочивания не требуется
                        self.assertEqual(sorted(values), sorted(original))

    def test_partition(self):
        original = [12, 71, 35, 80, 61, 50, 87, 11, 20]
        values = original[:]
        p = partition(values, 0, len(values) - 1, random.Random(1))
        pivot = values[p]
        for x in values[:p]:
            self.assertTrue(x <= pivot)
        for x in values[p + 1:]:
            self.assertTrue(x > pivot)
        # опорный занимает окончательное место
        self.assertEqual(sorted(original)[p], pivot)
        self.assertEqual(sorted(values), sorted(original))


if __name__ == "__main__":
    unittest.main()
