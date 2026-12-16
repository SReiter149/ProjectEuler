"""
PROBLEM:
The radical of n, rad(n), is the product of the distinct prime factors of n. For example, 504 = 23 × 32 × 7, so rad(504) = 2 × 3 × 7 = 42.

If we calculate rad(n) for 1 ≤ n ≤ 10, then sort them on rad(n), and sorting on n if the radical values are equal, we get:

Unsorted 	Sorted
n rad(n)	n rad(n) k
1	1	 	1	1	1
2	2	 	2	2	2
3	3	 	4	2	3
4	2	 	8	2	4
5	5	 	3	3	5
6	6	 	9	3	6
7	7	 	5	5	7
8	2	 	6	6	8
9	3	 	7	7	9
10	10	 	10	10	10
Let E(k) be the kth element in the sorted n column; for example, E(4) = 8 and E(6) = 9.

If rad(n) is sorted for 1 ≤ n ≤ 100000, find E(10000).
ANSWER: 21417
COMPLEXITY
"""
import time
from useful_functions import test, sieve_of_eratosthenes
# import numpy as np
# np.set_printoptions(threshold= sys.maxsize)
# np.set_printoptions(linewidth=np.inf)
# import math
# from itertools import permutations, enumerate

def rad(n, primes):
    i = 0
    answer = 1
    # if n in primes:
    #     return n

    while True:
        if (n / primes[i]) % 1 == 0:
            while (n / primes[i]) % 1 == 0:
                n = n//primes[i]
            answer *= primes[i]
            if n < primes[i]:                
                break
        i += 1
    return answer


def brute_force(cap = 100000, find = 10000):
    primes = sieve_of_eratosthenes(cap + 1)
    print("primes found")
    rads = [[1,1]]
    for i in range(2, cap+1): rads.append([i, rad(i, primes)])
    rads.sort(key = lambda rads: rads[1])
    return rads[find - 1][0]
    

def eligant_solution():
    pass

if __name__ == "__main__":
    # primes = sieve_of_eratosthenes(10)
    # print(primes)
    # print(rad(9, primes))

    test(brute_force,1)
    print()
    test(eligant_solution,1)