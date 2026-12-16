"""
PROBLEM: 
The positive integers, x, y, and z, are consecutive terms of an arithmetic progression. Given that n is a positive integer, the equation, x^2 − y^2 − z^2 = n, has exactly one solution when n = 20:

13^2 − 10^2 − 7^2 = 20

In fact there are twenty-five values of n below one hundred for which the equation has a unique solution.

How many values of n less than fifty million have exactly one solution?
ANSWER: 2544559
COMPLEXITY:
"""
from useful_functions import test
from math import ceil
from time import time


def eligant_solution(cap = 50_000_000, solutions = 1):
    found_solutions = [0 for i in range(cap)]
    t1 = time()
    for x in range(1,cap):
        a = ceil(x/3)
        while True:
            n = (3*a - x) * (a + x)
            if n >= cap:
                break
            found_solutions[n] += 1
            a += 1
    print(f"run time - {time() - t1}")
    return found_solutions.count(solutions)

def PE_solution(cap = 50_000_000, solutions = 1):
    found_solutions = [0 for i in range(cap)]
    t1 = time()
    for a in range(1, cap):
        b = 4 - (a % 4)
        while a*b < cap and b < 3*a:
            found_solutions[a*b] += 1
            b += 4
    print(f"run time - {time() - t1}")
    return found_solutions.count(solutions)

if __name__ == "__main__":
    test(eligant_solution,1)
    print()
    test(PE_solution, 1)

"""
NOTES:
"""