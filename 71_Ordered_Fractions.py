"""
PROBLEM: Consider the fraction, n/d, where n and d are positive integers. If n<d and HCF(n,d)=1, it is called a reduced proper fraction.

If we list the set of reduced proper fractions for d ≤ 8 in ascending order of size, we get:

1/8, 1/7, 1/6, 1/5, 1/4, 2/7, 1/3, 3/8, 2/5, 3/7, 1/2, 4/7, 3/5, 5/8, 2/3, 5/7, 3/4, 4/5, 5/6, 6/7, 7/8

It can be seen that 2/5 is the fraction immediately to the left of 3/7.

By listing the set of reduced proper fractions for d ≤ 1,000,000 in ascending order of size, find the numerator of the fraction immediately to the left of 3/7.
ANSWER:
COMPLEXITY
"""
import time
from useful_functions import test
from math import gcd 
# import numpy as np
# np.set_printoptions(threshold= sys.maxsize)
# np.set_printoptions(linewidth=np.inf)
# import math
# fro itertools import permutations


def main(numerator = 3, denominator = 7, cap = 1_000_000):
    answer = [0,1]
    for i in [j for j in range(1,cap+1) if j != denominator]:
        test_numerator = numerator * i // denominator
        if gcd(test_numerator, i) == 1:
            if (numerator/denominator) - (test_numerator / i) < (numerator/denominator) - (answer[0]/answer[1]):
                answer = [test_numerator, i]
    return answer[0], answer

if __name__ == "__main__":
    test(main,1)