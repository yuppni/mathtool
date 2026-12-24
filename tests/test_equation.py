import unittest
from calc.equation import *
from calc.sorting import quick

class EquationTests(unittest.TestCase):
    def tests(self):
        b = solve(1,2,-3)[2]
        a = [1,-3]
        quick(b)
        quick(a)
        self.assertEqual(a,b)