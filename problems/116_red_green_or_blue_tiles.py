"""
PROBLEM
A row of five grey square tiles is to have a number of its tiles replaced with coloured oblong tiles chosen from red (length two), green (length three), or blue (length four). How many different ways can the grey tiles in a row measuring fifty units in length be replaced if colours cannot be mixed and at least one coloured tile must be used?
"""

"""
ANSWER: 20492570929
COMPLEXITY:
"""

import time
from useful_functions import test
# import numpy as np
# np.set_printoptions(threshold= sys.maxsize)
# np.set_printoptions(linewidth=np.inf)
# import math
# from itertools import permutations, enumerate


def brute_force():
    answer = 0
    #case 1
    new_ways = [0,0,1, 1]
    total_ways = [0,0,1, 2]
    for i in range(44):
        new_ways.append(total_ways[-2] + 1)
        total_ways.append(total_ways[-1] + new_ways[-1])
    answer += total_ways[-1]
    #case 2
    new_ways = [0,0,0,1,1,1]
    total_ways = [0,0,0,1,2,3]
    for i in range(44):
        new_ways.append(total_ways[-3] + 1)
        total_ways.append(total_ways[-1] + new_ways[-1])
    answer += total_ways[-1]
    #case 3

    new_ways = [0,0,0,0,1,1,1,1]
    total_ways = [0,0,0,0,1,2,3,4]
    for i in range(43):
        new_ways.append(total_ways[-4] + 1)
        total_ways.append(total_ways[-1] + new_ways[-1])
    print(new_ways, total_ways)
    answer += total_ways[-1]
    return answer
    

def eligant_solution():
    pass

if __name__ == "__main__":
    test(brute_force,1)
    print()
    test(eligant_solution,1)

"""
NOTES:


"""