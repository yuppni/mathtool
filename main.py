from calc.sorting import *
from time import *
from calc.arrays import *

a = fill(1000)
def new_finc(sorting):
    d = a.copy()
    c = perf_counter()
    sorting(d)
    b = perf_counter() - c
    print(sorting, d[:3],d[-3:],b)


# a = [2, 6, 7]
# def sot(s):
#     s[1]=20

# print(sot(a))
# print(a)
new_finc(quick)
# new_finc(selection)
# new_finc(bubble)
# new_finc(insertion)
new_finc(counting)
# new_finc(merge)
# new_finc(heap)