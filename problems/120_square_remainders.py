"""
PROBLEM: Let r be the remainder when (a−1)^n + (a+1)^n is divided by a^2.

For example, if a = 7 and n = 3, then r = 42: 63 + 83 = 728 ≡ 42 mod 49. And as n varies, so too will r, but for a = 7 it turns out that rmax = 42.

For 3 ≤ a ≤ 1000, find ∑ rmax.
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


def brute_force(min = 3, max = 1000):
    answer = 0
    for num in range(min, max + 1):
        max = 0
        for n in range((num * num)//2 + 1):
            temp = (num - 1)^n + (num + 1)^n % (num^2)
            if temp > max:
                max = temp
        answer += max
    return answer

def eligant_solution(floor = 3, roof = 1000):
    answer = 0
    for a in range(floor, roof + 1):
        answer += 2*a*int((a - 1)/2)
    return answer

if __name__ == "__main__":
    # test(brute_force,1)
    test(eligant_solution,1)