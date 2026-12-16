"""
PROBLEM:
2^7 = 128 is the first power of two whose leading digits are "12".
The next power of two whose leading digits are "12" is 2^80

Define p(L,n) to be the nth-smallest value of j such that the base 10 representation of 2^j begins with the digits of L. So p(12, 1) = 7 and p(12,2) = 80.

You are also given that p(123,45) = 12710

Find p(123, 678910)

ANSWER: 193060223
COMPLEXITY: O(N^2)
"""
import time
from useful_functions import test
import math
from math import log10 as log
# import numpy as np
# np.set_printoptions(threshold= sys.maxsize)
# np.set_printoptions(linewidth=np.inf)
# import math
# from itertools import permutations, enumerate

def brute_force(L = 123, n = 678910):
    i = 0
    j = 0
    L = list(str(L))
    while j != n:
        power = 2 ** i
        if list(str(power))[0:2] == L:
            j += 1
            print(i, j)
        i += 1

def log_method(cap):
    lower = log(1.23)
    upper = log(1.24)
    constant = log(2) / log(10)
    print(upper, lower)
    answers = []
    i = 0
    while len(answers) < cap:
        x = i * constant
        if lower < x - int(x) < upper:
            answers.append(i)
        i += 1
    return answers[-1]

def main(cap = 678910):
    return log_method(cap)

if __name__ == "__main__":
    test(main, 1)