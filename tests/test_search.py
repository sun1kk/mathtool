"""Модульные тесты двоичного поиска (binary_search в calc/arrays.py)."""

import unittest

from calc.arrays import binary_search


class BinarySearchTests(unittest.TestCase):
    """Найденное и отсутствующее значение, индекс 0, повторы."""

    def test_found(self):
        values = [-76, -5, 24, 43, 81]
        for target in values:
            with self.subTest(target=target):
                index = binary_search(values, target)
                self.assertIsNotNone(index)
                self.assertEqual(values[index], target)

    def test_first_index_is_zero(self):
        index = binary_search([-76, -5, 24], -76)
        self.assertIsNotNone(index)      # индекс 0 — корректный результат
        self.assertEqual(index, 0)

    def test_not_found(self):
        values = [-76, -5, 24, 43, 81]
        for target in (-100, 0, 15, 100):
            with self.subTest(target=target):
                self.assertIsNone(binary_search(values, target))

    def test_repeats(self):
        values = [1, 2, 2, 2, 3]
        index = binary_search(values, 2)
        self.assertIsNotNone(index)
        self.assertEqual(values[index], 2)   # конкретный индекс при повторах не требуется


if __name__ == "__main__":
    unittest.main()
