"""
PROBLEM: How many continued fractions for N ≤ 10_000 have an odd period
ANSWER: 1322
COMPLEXITY
"""
import time
from useful_functions import test
from decimal import *
# import numpy as np
# np.set_printoptions(threshold= sys.maxsize)
# np.set_printoptions(linewidth=np.inf)
import math
# from itertools import permutations, enumerate

def continued_fraction(n):
    ROUND = 10
    getcontext().prec = 250
    root = Decimal(n).sqrt()
    x = [root]
    a = [int(x[-1])]
    x_round = [round(x[-1], ROUND)]
    while True:
        x.append(1/(x[-1] - a[-1]))
        a.append(int(x[-1]))
        current_round = round(x[-1], ROUND)
        if current_round in x_round:
            # print(x,x_round, a)
            return len(x_round) - x_round.index(current_round)
        x_round.append(current_round)


def brute_force(cap = 10_000):
    lengths = []
    
    squares = [i**2 for i in range(int((cap+1)**0.5) + 1)]
    checks = [i for i in range(1,cap + 1) if (i not in squares)]
    for n in checks:
        lengths.append(continued_fraction(n))
    
    print(max(lengths))
    odds = [length for length in lengths if length % 2 == 1]
    print(len(odds))
def eligant_solution():
    pass

if __name__ == "__main__":
    # print(continued_fraction(1000))
    test(brute_force,1, 10000)
    print()
    # test(eligant_solution,1)