"""
PROBLEM: Find the smallest x + y + z with integers x > y > z > 0 such that x + y, x − y, x + z, x − z, y + z, y − z are all perfect squares.
ANSWER:
COMPLEXITY:
"""
from useful_functions import test
from itertools import combinations

def testing(cap = 100):
    for x in range(1, cap):
        for y in range(1, x):
            n = x * x - y * y
            root = int((n) ** 0.5)
            if root * root == n:
                print(x,y)

def is_valid(x,y):
    n = x+y
    root = int((n) ** 0.5)
    if root * root == n:
        n = x - y
        root = int((n) ** 0.5)
        if root * root == n:
            return True
    return False

def brute_force():
    x = 1
    while True:
        if x % 1_000 == 0:
            print(x)
        solutions = []
        for y in range(1, x):
            if is_valid(x,y):
                solutions.append(y)
        if len(solutions) >= 2:
            for b,a in combinations(solutions, 2):
                if is_valid(a,b):
                    return a,b,x
        x += 1
    pass

def is_valid2(x,y):
    n = x-y
    root = int(n ** 0.5)
    if root * root == n:
        return True
    return False

def eligant_solution():
    m = 1
    solutions = {}
    while True:
        square = m * m
        for y in range(1, square//2):
            x = square - y
            if is_valid2(x,y):
                if y in solutions.keys():
                    for z in solutions[y]:
                        if is_valid(max(x,z), min(x,z)):
                            return x + y + z
                    solutions[y].append(x)
                else:
                    solutions[y] = [x]
                

        m += 1
    pass

if __name__ == "__main__":
    # testing()
    # test(brute_force,1)
    print()
    test(eligant_solution,1)

"""
NOTES:
"""