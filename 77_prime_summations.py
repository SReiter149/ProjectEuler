"""
PROBLEM:
It is possible to write ten as the sum of primes in exactly five different ways:

7 + 3
5 + 5
5 + 3 + 2
3 + 3 + 2 + 2
2 + 2 + 2 + 2 + 2

What is the first value which can be written as the sum of primes in over five thousand different ways?
ANSWER:71
COMPLEXITY
"""
import time
from useful_functions import test, sieve_of_eratosthenes
# import numpy as np
# np.set_printoptions(threshold= sys.maxsize)
# np.set_printoptions(linewidth=np.inf)
# import math
# from itertools import permutations, enumerate



def main(floor = 5000):
    primes = sieve_of_eratosthenes(80)
    target = 71
    while True:
        ways = [0 for i in range(target + 1)]
        ways[0] = 1
        for p in primes:
            for i in range(p, target + 1):
                ways[i] += ways[i-p]
            print(ways)
        if ways[target] > floor:
            return target
        target += 1


    pass

if __name__ == "__main__":
    test(main,1)