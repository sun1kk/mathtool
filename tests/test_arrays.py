"""Модульные тесты перемешивания (shuffle в calc/arrays.py)."""

import unittest

from calc.arrays import shuffle


class ShuffleTests(unittest.TestCase):
    """Тесты функции shuffle: состав, крайние случаи, воспроизводимость."""

    def test_composition(self):
        original = [2, 2, -1, 5]
        values = original[:]
        result = shuffle(values, seed=1)
        self.assertIsNone(result)
        self.assertEqual(sorted(values), sorted(original))

    def test_empty(self):
        values = []
        self.assertIsNone(shuffle(values, seed=1))
        self.assertEqual(values, [])

    def test_one_element(self):
        values = [7]
        shuffle(values, seed=1)
        self.assertEqual(values, [7])

    def test_equal_values(self):
        values = [4, 4, 4, 4]
        shuffle(values, seed=1)
        self.assertEqual(values, [4, 4, 4, 4])

    def test_repeats(self):
        original = [3, 1, 3, 2, 1, 3, -100, 100]
        values = original[:]
        shuffle(values, seed=5)
        self.assertEqual(len(values), len(original))
        self.assertCountEqual(values, original)

    def test_same_seed_same_result(self):
        original = [12, 71, 35, 80, 61, 50, 87, 11, 20]
        first = original[:]
        second = original[:]
        shuffle(first, seed=1)
        shuffle(second, seed=1)
        self.assertEqual(first, second)


if __name__ == "__main__":
    unittest.main()
