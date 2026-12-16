"""
PROBLEM
Find the sum of all the numbers less than 10^8 that are both palindromic and can be written as the sum of consecutive squares.
"""

"""
ANSWER: 2906969179
COMPLEXITY:
"""

import time
from useful_functions import test
# import numpy as np
# np.set_printoptions(threshold= sys.maxsize)
# np.set_printoptions(linewidth=np.inf)
# import math
# from itertools import permutations, enumerate

def is_palindromic(n):
    n = str(n)
    return n == n[::-1]

def brute_force(cap = 10 ** 8):
    length = 2
    palindromic_sums = []
    while True:
        check_list = [i**2 for i in range(1, length + 1)]
        if sum(check_list) > cap:
            break
        i = length + 1
        while True:
            check = sum(check_list)
            if check > cap:
                break
            if is_palindromic(check):
                palindromic_sums.append(check)

            check_list.pop(0)
            check_list.append(i ** 2)
            i += 1
        length += 1
    return sum(set(palindromic_sums))

def eligant_solution():
    pass

if __name__ == "__main__":
    test(brute_force,1,)
    # print()
    # test(eligant_solution,1)

"""
NOTES:


"""