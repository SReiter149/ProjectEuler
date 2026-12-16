"""
PROBLEM
A composite is a number containing at least two prime factors. For example, 15 = 3 × 5; 9 = 3 × 3; 12 = 2 × 2 × 3.

There are ten composites below thirty containing precisely two, not necessarily distinct, prime factors: 4, 6, 9, 10, 14, 15, 21, 22, 25, 26.

How many composite integers, n < 10^8, have precisely two, not necessarily distinct, prime factors?
"""

"""
ANSWER: 17427258
COMPLEXITY:
"""

import time
from useful_functions import test
import numpy as np
import bisect
# np.set_printoptions(threshold= sys.maxsize)
# np.set_printoptions(linewidth=np.inf)
# import math
# from itertools import permutations, enumerate


def sieve_of_eratosthenes(cap:int):
    '''
    input: the max number to check if it's prime
    output: the list of primes
    '''
    cap += 1
    cross_limit = int(cap**0.5)+1
    sieve = np.ones(cap//2, dtype=bool)
    for i in range(3,cross_limit,2):
        if sieve[i//2]:
            sieve[i*i//2::i] = False
    return np.r_[2, 2*np.nonzero(sieve)[0][1::]+1]

def brute_force(cap = 10**8):
    
    answer = 0
    
    primes = sieve_of_eratosthenes(cap)
    
    primes_less = [0] * primes[0]
    k = 0
    for i in range(len(primes)-1):
        k += 1
        primes_less.extend([k] * (primes[i + 1] - primes[i]))
    k += 1
    primes_less.extend([k] * (cap - primes[-1]))

    print(len(primes_less))

    print(f"there are {len(primes)} primes")

    limit = primes_less[int(cap ** 0.5) + 1]
    for k in range(1, limit + 1):
        answer += primes_less[cap // primes[k - 1]] - k + 1

    return answer

def eligant_solution():
    pass

if __name__ == "__main__":
    test(brute_force,1, 10**8)
    print()
    test(eligant_solution,1)

"""
NOTES:


# def brute_force(cap = 10**8):
#     answer = 0
#     primes = sieve_of_eratosthenes(cap)
#     print(f"there are {len(primes)} primes")

#     def count_primes(n):
#         return len(primes[primes < n])

#     for i in range(1, count_primes(cap ** 0.5) + 1):
#         answer += (count_primes(cap / primes[i]))
#     return answer
"""