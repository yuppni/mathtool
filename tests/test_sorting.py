import unittest
from calc.sorting import METHODS


class SortingTests(unittest.TestCase):

    def test_methods(self):
        examples = [
            [5],
            [3, 1, 2, 2, -1],
            [1, 2, 3, 4, 5],
            [5, 4, 3, 2, 1]
        ]

        for name, method in METHODS.items():
            for descending in [False, True]:
                for original in examples:
                    with self.subTest(
                        method=name,
                        descending=descending,
                        original=original
                    ):
                        values = original[:]
                        expected = sorted(
                            original, reverse=descending
                        )

                        result = method(values, descending)

                        self.assertIsNone(result)
                        self.assertEqual(values, expected)