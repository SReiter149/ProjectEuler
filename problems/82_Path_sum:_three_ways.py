"""
PROBLEM:
The minimal path sum in the 5 by 5 matrix below, by starting in any cell in the left column and finishing in any cell in the right column, and only moving up, down, and right, is indicated in red and bold; the sum is equal to 994.

Find the minimal path sum from the left column to the right column in matrix.txt (right click and "Save Link/Target As..."), a 31K text file containing an 80 by 80 matrix.

ANSWER:
COMPLEXITY
"""
import time
from useful_functions import test
import sys
import numpy as np


np.set_printoptions(threshold= sys.maxsize)
np.set_printoptions(linewidth=np.inf)
# import math
# from itertools import permutations, enumerate


def main(file = "files/p082_matrix.txt"):
    matrix = open(file).read().strip()
    
    matrix = matrix.split("\n")
    matrix = [i.split(",") for i in matrix]
    matrix = np.array(matrix).astype(int)
    SIZE = matrix.shape[0]
    fastest = np.full_like(matrix[0], SIZE * 2 * 9999)

    for i in (SIZE - 2, -1, -1):
        fastest[0] += matrix[0,i]
        for j in range(1, SIZE):
            fastest[j] = min(fastest[j -1] + matrix[j,i], fastest[j] + matrix[j,i])

    for j in range(SIZE - 2, -1, -1):
        fastest = min(fastest[j], fastest[j + 1] + matrix[j,i])

    print(fastest)
if __name__ == "__main__":
    test(main,1)