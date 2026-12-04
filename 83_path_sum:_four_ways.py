"""
PROBLEM: 
NOTE: This problem is a significantly more challenging version of Problem 81.

In the 5 by 5 matrix below, the minimal path sum from the top left to the bottom right, by moving left, right, up, and down, is indicated in bold red and is equal to 2297.

Find the minimal path sum from the top left to the bottom right by moving left, right, up, and down in matrix.txt (right click and "Save Link/Target As..."), a 31K text file containing an 80 by 80 matrix.
ANSWER: 425185
COMPLEXITY
"""
import time
from useful_functions import test
import sys
import numpy as np


np.set_printoptions(threshold= sys.maxsize)
np.set_printoptions(linewidth=np.inf)

# import numpy as np
# np.set_printoptions(threshold= sys.maxsize)
# np.set_printoptions(linewidth=np.inf)
# import math
# from itertools import permutations, enumerate


def brute_force(file = "files/p083_matrix.txt"):
    #https://en.wikipedia.org/wiki/Dijkstra%27s_algorithm
    #turns out I bascially did this on accident LOL
    # matrix = [[131, 673,234,103,18], [201,96,342,965,150],[630,803,746,422,111],[537,699,497,121,956],[805,732,524,37,331]]
    matrix = open(file).read().strip()
    
    matrix = matrix.split("\n")
    matrix = [i.split(",") for i in matrix]
    matrix = np.array(matrix).astype(int)
    SIZE = matrix.shape[0]
    fastest = np.full_like(matrix, SIZE * 2 * 9999)
    fastest[0][0] = matrix[0][0]
    last_changes = np.zeros_like(matrix)
    current_changes = np.zeros_like(matrix)

    last_changes[0][0] = 1
    while np.all(last_changes == 0) == False:
        changes = np.where(last_changes == 1)
        for i in range(len(changes[0])):
            index = [changes[0][i], changes[1][i]]
            #check down
            if index[1] < SIZE - 1:
                if fastest[index[0]][index[1]] + matrix[index[0]][index[1] + 1] < fastest[index[0]][index[1] + 1]:
                    fastest[index[0]][index[1] + 1] = fastest[index[0]][index[1]] + matrix[index[0]][index[1] + 1] 
                    current_changes[index[0]][index[1] + 1]  = 1

            #check up
            if index[1] > 0:
                if fastest[index[0]][index[1]] + matrix[index[0]][index[1] - 1] < fastest[index[0]][index[1] - 1]:
                    fastest[index[0]][index[1] - 1] = fastest[index[0]][index[1]] + matrix[index[0]][index[1] - 1] 
                    current_changes[index[0]][index[1] - 1]  = 1
            
            #check left
            if index[0] > 0:
                if fastest[index[0]][index[1]] + matrix[index[0] - 1][index[1]] < fastest[index[0] - 1][index[1]]:
                    fastest[index[0] - 1][index[1]] = fastest[index[0]][index[1]] + matrix[index[0]- 1][index[1]] 
                    current_changes[index[0] - 1][index[1]]  = 1

            #check right
            if index[0] < SIZE - 1:
                if fastest[index[0]][index[1]] + matrix[index[0] + 1][index[1]] < fastest[index[0] + 1][index[1]]:
                    fastest[index[0] + 1][index[1]] = fastest[index[0]][index[1]] + matrix[index[0] + 1][index[1]] 
                    current_changes[index[0] + 1][index[1]]  = 1
        last_changes = np.copy(current_changes)
        current_changes = np.zeros_like(matrix)
    return fastest[-1][-1]

def eligant_solution():
    pass

if __name__ == "__main__":
    test(brute_force,10)
    print()
    test(eligant_solution,1)