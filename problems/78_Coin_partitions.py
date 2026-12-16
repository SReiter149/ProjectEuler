"""
PROBLEM: 
Let p(n) represent the number of different ways in which n coins can be separated into piles. For example, five coins can be separated into piles in exactly seven different ways, so p(5)=7.

OOOOO
OOOO   O
OOO   OO
OOO   O   O
OO   OO   O
OO   O   O   O
O   O   O   O   O
Find the least value of n for which p(n) is divisible by one million.

ANSWER: 55374
COMPLEXITY
"""
import time
from useful_functions import test
import numpy as np
# import numpy as np
# np.set_printoptions(threshold= sys.maxsize)
# np.set_printoptions(linewidth=np.inf)
# import math
# from itertools import permutations, enumerate

def pentagonal_num(n):
    #gets the nth pentagonal number
    return int((3 * n - 1) * n / 2)

def main(divisible = 1_000_000):
    partitions = [1]
    pentagonals = [1]
    answer = 0
    next_pentagonal = 2
    while partitions[-1] % divisible != 0:
        if len(partitions) == next_pentagonal:
            pentagonals.append(next_pentagonal)
            n = len(pentagonals) // 2 + 1
            if len(pentagonals) % 2 == 0:
                next_pentagonal = pentagonal_num(n)
            else:
                next_pentagonal = pentagonal_num(-n)
        next_partition = np.array([partitions[-i] for i in pentagonals])
        multiply = np.array([1 if i % 4 < 2 else -1 for i in range(len(next_partition))])
        next_partition = multiply * next_partition
        partitions.append(np.sum(next_partition) % divisible)
        answer += 1
    return answer
    pass

if __name__ == "__main__":
    test(main,1)