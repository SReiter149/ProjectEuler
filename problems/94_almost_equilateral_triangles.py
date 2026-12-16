"""
PROBLEM: 
It is easily proved that no equilateral triangle exists with integral length sides and integral area.

We shall define an almost equilateral triangle to be a triangle for which two sides are equal and the third differs by no more than one unit.

Find the sum of the perimeters of all almost equilateral triangles with integral side lengths and area and whose perimeters do not exceed one billion (1,000,000,000).
"""

"""
ANSWER:
COMPLEXITY:
"""

import time
from useful_functions import test
# import numpy as np
# np.set_printoptions(threshold= sys.maxsize)
# np.set_printoptions(linewidth=np.inf)
# import math
# from itertools import permutations, enumerate

def herons_formula(a,b,c):
    s = (a+b+c)/2
    area = (s * (s-a) * (s-b) * (s-c)) ** 0.5
    return area, area % 1 == 0 

def area(a,b):
    area = ((a**2 - (b/2)**2) ** 0.5) * b/2
    return area, area % 1 == 0 

def brute_force(cap = 1_000_000_000):
    answer = 0
    for a in range(2, cap // 3):
        if area(a,a-1)[1]:
            answer += (3*a - 1)
        
        if area(a, a+1)[1]:
            answer += (3*a + 1)

    return answer

def is_valid(x, y):
    check = 4 * x**2 - y**2
    root = int(check ** 0.5)
    return root ** 2 == check

def brute_force2(cap = 1_000_000_000):
    answer = 0
    x = 2
    while 3 * x + 1 < cap:
        if is_valid(x,x+1):
            answer += 3 * x + 1
        x += 1
    
    x = 2
    while 3 * x - 1 < cap:
        if is_valid(x, x-1):
            answer += 3 * x - 1
        x += 1
    return answer


def eligant_solution():
    pass

if __name__ == "__main__":
    test(brute_force2,1)
    print()
    # test(eligant_solution,1)

"""
NOTES:
312532471928917562
"""