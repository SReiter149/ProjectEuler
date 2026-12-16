"""
PROBLEM: It is possible to write five as a sum in exactly six different ways:

4 + 1
3 + 2
3 + 1 + 1
2 + 2 + 1
2 + 1 + 1 + 1
1 + 1 + 1 + 1 + 1

How many different ways can one hundred be written as a sum of at least two positive integers?

ANSWER: 19056929
WORK
1 = 1+0-1
2 = 2+1-1
4 = 3+2-1
6 = 4+3-1
10 = 6+5-1
14 = 7+6+2+1-2 
21 = 8+7+7-1
29
41
55
COMPLEXITY
"""
import time
from useful_functions import test
# import numpy as np
# np.set_printoptions(threshold= sys.maxsize)
# np.set_printoptions(linewidth=np.inf)
# import math
# from itertools import permutations

def main2(cap = 100):
    ways = [0 for i in range(cap + 1)]
    ways[0] = 1
    for i in range(1,cap):
        for j in range(i, cap + 1):
            ways[j] += ways[j-i]
        print(ways[:20])
    return ways[-1], ways 


def main(cap = 100):
    solutions = {2:[[1,1]]}
    for number in range(3,cap + 1):
        number_solution = []
        print(number)
        for last_solution in solutions[number - 1]:
            possible = last_solution.copy()
            possible.append(1)
            possible.sort()
            if possible not in number_solution:
                number_solution.append(possible)
            for i in range(len(last_solution)):
                possible = last_solution.copy()
                possible[i] += 1
                possible.sort()
                if possible not in number_solution:
                    number_solution.append(possible)
        solutions[number] = number_solution

    answer = []
    for i in range(2,cap + 1):
        answer.append(len(solutions[i]))
    return answer

if __name__ == "__main__":
    test(main2,1)