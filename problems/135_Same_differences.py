"""
PROBLEM:
Given the positive integers, x, y, and z, are consecutive terms of an arithmetic progression, the least value of the positive integer, n, for which the equation, x^2 − y^2 − z^2 = n, has exactly two solutions is n = 27:

34^2 − 27^2 − 20^2 = 12^2 − 9^2 − 6^2 = 27

It turns out that n = 1155 is the least value which has exactly ten solutions.

How many values of n less than one million have exactly ten distinct solutions?
ANSWER:4989
COMPLEXITY:
"""
from useful_functions import test
from math import ceil
from time import time

def brute_force(cap = 1_000_000, solutions = 10):
    answer = 0
    for n in range(1, cap + 1):
        solution_set = set()
        for a in range(ceil((n ** 0.5) / 2),n):
            temp = (4 * a ** 2 - n) ** 0.5
            if temp%1 == 0:                
                solution_set.add(a + temp)
                x2 = a - temp
                if x2 > 0:
                    solution_set.add(x2)
        if len(solution_set) == 10:
            print(n, solution_set)
            answer += 1
    return answer

    pass

def eligant_solution(cap = 1_000_000, solutions = 10):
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

def PE_solution(cap = 1_000_000, solutions = 10):
    found_solutions = [0 for i in range(cap)]
    t1 = time()
    for a in range(1, cap):
        b = 4 - (a % 4)
        while a*b < cap and b < 3*a:
            found_solutions[a*b] += 1
            b += 4
    print(f"run time - {time() - t1}")
    return found_solutions.count(solutions)

    pass

if __name__ == "__main__":
    # test(brute_force,1, 1_000_000)
    # print()
    test(eligant_solution,1, 1_000_000)
    print()
    test(PE_solution, 1)

"""
NOTES:
"""