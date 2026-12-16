"""
The cube, 41063625 (3453), can be permuted to produce two other cubes: 56623104 (3843) and 66430125 (4053). In fact, 41063625 is the smallest cube which has exactly three permutations of its digits which are also cube.

Find the smallest cube for which exactly five permutations of its digits are cube.

ANSWER: 127035954683
COMPLEXITY: O(N^2)
"""
import time
from useful_functions import test
# import numpy as np
# np.set_printoptions(threshold= sys.maxsize)
# np.set_printoptions(linewidth=np.inf)
# import math
# from itertools import permutations


def main():
    cubes = [{},{},{}]
    i = 1
    while True:
        temp = list(str(i**3))
        temp.sort()
        temp = str(temp)
        if temp in cubes[i%3].keys():
            cubes[i%3][temp].append(i)
            if len(cubes[i%3][temp]) == 5:
                return cubes[i%3][temp][0] ** 3
        else:
            cubes[i%3][temp] = [i]
        i += 1

if __name__ == "__main__":
    test(main,1)