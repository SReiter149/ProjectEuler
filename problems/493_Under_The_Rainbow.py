"""
PROBLEM
70 coloured balls are placed in an urn, 10 for each of the seven rainbow colours.
What is the expected number of distinct colours in 20 randomly picked balls?
Give your answer with nine digits after the decimal point (a.bcdefghij).

ANSWER:6.818741802
COMPLEXITY
"""
import time
from useful_functions import test
from math import comb, factorial, perm

# import numpy as np
# np.set_printoptions(threshold= sys.maxsize)
# np.set_printoptions(linewidth=np.inf)
# import math
# from itertools import permutations, enumerate

#1 color = not possible
#2 colors = 70 * 60 * 18!
#3 ways = 70 * 60 * 50 * 17!
#N ways = 10 * (7! / (7-N)!) * (20 - N)!!
def P_n_colors(n, picks = 20):
    ways = 1
    x1 = 70
    for i in range(1 ,n + 1):
        ways *= x1
        x1 -= 10
    x2 = 9 * n
    for i in range(picks - n):
        ways *= x2
        x2 -= 1
    return ways

#1 pick = 70
#2 picks = 70 * 9, 70 * 60
#3 picks = 70 * 9 * 8, 70 * 60 * 18, 70 * 60 * 50
#4 picks = 70 * 9 * 8 * 7, 70 * 60 * 18 * 17, 70 * 60 * 50, * 27


def main():
    total_ways = 0
    expected_number = 0
    for i in range(1,21):
        ways = P_n_colors(i)
        total_ways += ways
        expected_number += ways * i
    
    return round(expected_number / total_ways, 9)

def n_choose_m(n,m):
    return int(factorial(n) / (factorial(m)* factorial(n-m)))


def choose_way(colors = 7, each_color = 10, picks = 20):
    favorable = n_choose_m((colors - 1) * each_color, picks)
    total_ways = n_choose_m(colors * each_color, picks)

    not_picked = 1 - (favorable / total_ways)

    return round(colors * not_picked , 9)

if __name__ == "__main__":
    test(choose_way,1)