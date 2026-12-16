"""
PROBLEM:
We define an S-number to be a natural number, n, that is a perfect square and its square root can be obtained by splitting the decimal representation of n into 2 or more numbers then adding the numbers.

For example, 81 is an S-number because √81= 8 + 1.
6724 is an S-number: √6724 = 6 + 72 + 4 .
8281 is an S-number: √8281 = 8 + 2 + 81 + 82 + 8 + 1.
9801 is an S-number: √9801 = 98 + 0 + 1.

Further we define T(N) to be the sum of all  S-numbers n≤N. You are given T(10^4) = 41333.

Find T(10^12)

ANSWER:
COMPLEXITY
"""
import time
from useful_functions import test
import pdb
# import numpy as np
# np.set_printoptions(threshold= sys.maxsize)
# np.set_printoptions(linewidth=np.inf)
# import math
from itertools import combinations

def partitions(number):
     answer = set()
     answer.add((number, ))
     for x in range(1, number):
         for y in partitions(number - x):
             answer.add(tuple(((x, ) + y)))
        
     return sorted([x for x in answer])

def S_num_check(num, sqrt, partition_list):
    # tests if a number if an S number
    n_list = [int(i) for i in str(num)]
    for partition in partition_list[len(n_list) - 1]:
        count = 0
        partial_sum = 0
        for i in partition:
            partial_sum += sum([n_list[count: count + i][-(j+1)] * 10 ** j for j in range(i)])
            count += i
        if partial_sum == sqrt:
            # pdb.set_trace()
            return True
    return False

        

def brute_force(cap = 10**12):
    answer = 0
    partition_list = [partitions(i)[:-1] for i in range(12)]
    for i in range(int(cap ** 0.5) + 1):
        if S_num_check(i ** 2,i, partition_list):
            answer += i ** 2

    return answer

if __name__ == "__main__":
    # print(partitions(4))
    t1 = time.time()
    print(brute_force(10 ** 12))
    print(time.time() - t1)
    # S_num_check(81)
    # test(main,1)