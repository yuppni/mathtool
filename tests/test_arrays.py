import unittest
from calc.arrays import shuffle


class ShuffleTests(unittest.TestCase):

    def test_composition(self):
        examples = [
            [],
            [5],
            [3, 3, 3],
            [2, 2, -1, 5],
            [1, 2, 3, 4, 5]
        ]

        for original in examples:
            with self.subTest(original=original):
                values = original[:]
                result = shuffle(values, seed=1)

                self.assertIsNone(result)
                self.assertEqual(len(values), len(original))
                self.assertCountEqual(values, original)

    def test_reproducibility(self):
        original = [1, 2, 3, 4, 5]

        first = original[:]
        second = original[:]

        shuffle(first, seed=1)
        shuffle(second, seed=1)

        self.assertEqual(first, second)