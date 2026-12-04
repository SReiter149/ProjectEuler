"""
PROBLEM: 
Consider the fraction, n/d, where n and d are positive integers. If n<d and HCF(n,d)=1, it is called a reduced proper fraction.

If we list the set of reduced proper fractions for d ≤ 8 in ascending order of size, we get:

1/8, 1/7, 1/6, 1/5, 1/4, 2/7, 1/3, 3/8, 2/5, 3/7, 1/2, 4/7, 3/5, 5/8, 2/3, 5/7, 3/4, 4/5, 5/6, 6/7, 7/8

It can be seen that there are 3 fractions between 1/3 and 1/2.

How many fractions lie between 1/3 and 1/2 in the sorted set of reduced proper fractions for d ≤ 12,000?
ANSWER:
COMPLEXITY
"""
import time
from useful_functions import test
from math import floor, ceil, gcd
# import numpy as np
# np.set_printoptions(threshold= sys.maxsize)
# np.set_printoptions(linewidth=np.inf)
# import math
# from itertools import permutations


def brute_force(lower = 1/3, upper = 1/2, cap = 12_000):
    answers = set()
    for denominator in range(5, cap + 1):
        lower_numerator = ceil(denominator * lower)
        upper_numerator = floor(denominator * upper)
        for numerator in range(lower_numerator, upper_numerator + 1):
            divisor = gcd(numerator, denominator)
            answers.add((numerator//divisor, denominator//divisor))
    answers = list(answers)
    answers.sort()
    return len(answers) - 2

def main():
    lengths = []
    for i in range(5,50):
        lengths.append(brute_force(cap = i))
    return lengths


if __name__ == "__main__":
    test(main, 1)