"""
PROBLEM:
Given that F_k is the first Fibonacci number for which the first nine digits AND the last nine digits are 1-9 pandigital, find k.
"""

"""
ANSWER: 329468
COMPLEXITY:
"""

import time
from useful_functions import test
from time import time; t=time()
from math import log10, sqrt
# import numpy as np
# np.set_printoptions(threshold= sys.maxsize)
# np.set_printoptions(linewidth=np.inf)
# import math
# from itertools import permutations, enumerate


def brute_force():
    fibonacci = [1,1]
    k = 2
    while True:
        fibonacci.append(fibonacci[-1] + fibonacci[-2])
        str_fib = str(fibonacci[-1])
        k += 1
        end = set(list(str_fib[-9:]))
        if len(end) == 9 and '0' not in end:
            start = set(list(str_fib[0:9]))
            fibonacci = fibonacci[-3:]
            print(k)
            if len(start) == 9 and '0' not in start:
                return k 


def eligant_solution():
    def is_pandigital(s):
        return set(str(s)) == set('123456789')

    M = 1000000000
    sqrt5 = sqrt(5)
    phi = log10((sqrt5+1)/2)
    logsqrt5 = log10(sqrt5)

    a, b, k = 1, 1, 2
    while True:
        a, b, k = b % M, a+b % M, k+1
        if is_pandigital(b):
            phik = phi*k-logsqrt5
            n = int(10**(phik-int(phi*k)+9))//10
            if is_pandigital(n): return k

if __name__ == "__main__":
    # test(brute_force,1)
    test(eligant_solution,1)

"""
NOTES:


"""