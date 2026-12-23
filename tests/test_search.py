import unittest
from calc.arrays import binary_search


class SearchTests(unittest.TestCase):

    def test_found(self):
        values = [-5, 1, 2, 2, 8]

        for target in [-5, 2, 8]:
            with self.subTest(target=target):
                index = binary_search(values, target)

                self.assertIsNotNone(index)
                self.assertEqual(values[index], target)

    def test_missing(self):
        values = [1, 2, 3]

        self.assertIsNone(binary_search(values, 5))