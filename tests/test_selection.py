import unittest
from calc.selection import statistic


class StatisticTests(unittest.TestCase):

    def test_example(self):
        original = [12, 71, 35, 80, 61, 50, 87, 11, 20]

        for k, expected in [(1, 11), (4, 35), (9, 87)]:
            with self.subTest(k=k):
                self.assertEqual(
                    statistic(original[:], k, seed=1), expected
                )

    def test_all_ranks(self):
        examples = [
            [5],
            [3, 1],
            [1, 2, 3, 4, 5],
            [5, 4, 3, 2, 1],
            [5, -1, 2, 2],
            [3, 3, 3, 3]
        ]

        for original in examples:
            expected = sorted(original)

            for k in range(1, len(original) + 1):
                for seed in [1, 2, 3]:
                    with self.subTest(original=original, k=k, seed=seed):
                        values = original[:]
                        result = statistic(values, k, seed)

                        self.assertEqual(result, expected[k - 1])
                        self.assertEqual(sorted(values), expected)

    def test_invalid_rank(self):
        examples = [
            ([], 1),
            ([1, 2, 3], 0),
            ([1, 2, 3], -1),
            ([1, 2, 3], 4),
            ([1, 2, 3], 1.5),
            ([1, 2, 3], True)
        ]

        for values, k in examples:
            with self.subTest(values=values, k=k):
                with self.assertRaises(ValueError):
                    statistic(values, k)