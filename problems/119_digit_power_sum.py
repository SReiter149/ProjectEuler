"""
PROBLEM:
We shall define an to be the nth term of this sequence and insist that a number must contain at least two digits to have a sum.
You are given that a2 = 512 and a10 = 614656.
Find a30.

ANSWER:248155780267521
COMPLEXITY:
"""
from useful_functions import test
from math import floor, ceil,log10

def sum_digits(n):
   r = 0
   while n:
       r, n = r + n % 10, n // 10
   return r

def brute_force(max_sum = 100, max_power = 10):
    solutions = set()
    sum = 2
    while sum < max_sum:
        power = 2
        while power < max_power:
            if sum_digits(sum ** power) == sum:
                solutions.add(sum ** power)
            power += 1
        sum += 1
    solutions = sorted(list(solutions))
    return solutions, solutions[29]
    pass

def eligant_solution(n = 30):
    pass

if __name__ == "__main__":
    test(brute_force,1)
    # print()
    test(eligant_solution,1)

"""
NOTES:
"""