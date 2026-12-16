"""
PROBLEM: 
Peter has nine four-sided (pyramidal) dice, each with faces numbered 1, 2, 3, 4.
Colin has six six-sided (cubic) dice, each with faces numbered 1, 2, 3, 4, 5, 6.

Peter and Colin roll their dice and compare totals: the highest total wins. The result is a draw if the totals are equal.

What is the probability that Pyramidal Pete beats Cubic Colin? Give your answer rounded to seven decimal places in the form 0.abcdefg
ANSWER:0.5731441
COMPLEXITY
SOURCES: 
https://www.lucamoroni.it/the-dice-roll-sum-problem/ 
"""
import time
from useful_functions import test
import numpy as np
from math import comb
# np.set_printoptions(threshold= sys.maxsize)
# np.set_printoptions(linewidth=np.inf)
# import math
# from itertools import permutations, enumerate

def P_of_n(p,n,s):
    k_max = int((p-n)/s)
    ways = 0
    for k in range(0, k_max + 1):
        temp = (-1) ** k * comb(n, k) * comb(p - s * k - 1, p - s*k - n)
        ways += (-1) ** k * comb(n, k) * comb(p - s * k - 1, p - s*k - n)
    return ways

def Peter_possibles(s = 4, n = 9):
    ways = [0 for _ in range(s * n + 1)]
    for p in range(n, s * n + 1):
        ways[p] = P_of_n(p, n, s)
    print(f"Peter: {ways}")
    return ways

def Colin_pssibles(s = 6, n = 6):
    ways = [0 for _ in range(s * n + 1)]
    for p in range(n, s * n + 1):
        ways[p] = P_of_n(p,n,s)
    print(f"Colin {ways}")
    return ways

def nice_way():
    Peter = Peter_possibles()
    Colin = Colin_pssibles()
    total_ways = (4 ** 9) * (6 ** 6)
    Peter_wins = [0 for _ in range(37)]
    winning_ways = 0
    for C in range(0, 37):
        for P in range(C +1,37):
            winning_ways += Colin[C] * Peter[P]

    return round(winning_ways / total_ways, 7)
    print(f"Wins {Peter_wins}")

def Peter_roll():
    rolls = np.random.randint(1,5,9)
    return np.sum(rolls)

def Colin_roll():
    rolls = np.random.randint(1,7,6)
    return np.sum(rolls)

def brute_force():
    rolls = 0
    peter_wins = 0
    while True:
        Peter = Peter_roll()
        Colin = Colin_roll()
        if Peter > Colin:
            peter_wins += 1
        rolls += 1
        if rolls % 100_000 == 0:
            print(round(peter_wins / rolls, 7))

    pass

if __name__ == "__main__":
    test(nice_way,1)