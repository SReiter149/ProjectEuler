"""
PROBLEM: 
Some positive integers n have the property that the sum [ n + reverse(n) ] consists entirely of odd (decimal) digits. For instance, 36 + 63 = 99 and 409 + 904 = 1313. We will call such numbers reversible; so 36, 63, 409, and 904 are reversible. Leading zeroes are not allowed in either n or reverse(n).

There are 120 reversible numbers below one-thousand.

How many reversible numbers are there below one-billion (10^9)?
ANSWER:
COMPLEXITY
"""
import time
from useful_functions import test
# import numpy as np
# np.set_printoptions(threshold= sys.maxsize)
# np.set_printoptions(linewidth=np.inf)
# import math
# from itertools import permutations, enumerate




def is_reversible(n):
    number = n
    if n % 10 == 0:
        return False
    reversed = 0
    while n > 0:
        reversed = 10 * reversed + n % 10
        n = n // 10
    
    reversed += number

    while reversed > 0:
        if (reversed % 10) % 2 == 0:
            return False
        reversed = reversed // 10

    return True


def brute_force(cap = 10**9):
    answer = 0
    for i in range(1,cap):
        if is_reversible(i):
            answer += 1
    return answer

def main(cap = 9):
    answer = 0
    for i in range(1, cap + 1):
        if i % 2 == 0:
            answer += 20 * (30 ** (i/2-1))
        elif i % 4 == 3:
            answer += 100 * 500 ** ((i+1)/4 - 1)
    return answer

if __name__ == "__main__":
    test(main, 1, )
