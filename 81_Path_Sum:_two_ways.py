"""
In the 5 by 5 matrix below, the minimal path sum from the top left to the bottom right, by only moving to the right and down, is indicated in bold red and is equal to 2427.

 
Find the minimal path sum from the top left to the bottom right by only moving right and down in matrix.txt (right click and "Save Link/Target As..."), a 31K text file containing an 80 by 80 matrix.
ANSWER: 427337
COMPLEXITY
"""
import time
from useful_functions import test
import sys
import numpy as np
np.set_printoptions(threshold= sys.maxsize)
np.set_printoptions(linewidth=np.inf)

# import math
# from itertools import permutations


def main(location = "files/p081_matrix.txt"):

    #setting up matrix
    matrix = open(location).read()
    matrix = matrix.split("\n")
    matrix = np.array([i.split(",") for i in matrix]).astype(int)
    max_value = np.max(matrix)

    fastest = np.zeros_like(matrix) 

    fastest[0,0] = matrix[0,0]

    for i in range(1,80):
        fastest[0,i] = matrix[0,i] + fastest[0,i-1]
        fastest[i,0] = matrix[i,0] + fastest[i-1,0]
        
    for i in range(1,80):
        for j in range(1,80):
            fastest[i,j] = min(fastest[i,j-1], fastest[i-1,j]) + matrix[i,j]
    answer = fastest[79,79]
    return answer

if __name__ == "__main__":
    test(main,1)