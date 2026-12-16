"""
PROBLEM: 
It is well known that if the square root of a natural number is not an integer, then it is irrational. The decimal expansion of such square roots is infinite without any repeating pattern at all.

The square root of two is 1.41421356237309504880..., and the digital sum of the first one hundred decimal digits is 475.

For the first one hundred natural numbers, find the total of the digital sums of the first one hundred decimal digits for all the irrational square roots.
ANSWER: 40886
COMPLEXITY
"""
import time
from useful_functions import test
# import numpy as np
# np.set_printoptions(threshold= sys.maxsize)
# np.set_printoptions(linewidth=np.inf)
# import math
# from itertools import permutations, enumerate
from decimal import *

def brute_force(cap = 100):
    getcontext().prec = 102
    answer = 0
    checks = [i for i in range(1,cap + 1)]
    for i in range(1, int(cap ** 0.5) + 1):
        checks.remove(i**2)
    print(checks)
    for number in checks:
        root = Decimal(number).sqrt()
        root = list(str(root))[:101]
        root.remove(".")
        answer += sum([int(i) for i in root])
    return answer

def eligant_solution():
    pass

if __name__ == "__main__":
    test(brute_force,1)
    print()
    test(eligant_solution,1)