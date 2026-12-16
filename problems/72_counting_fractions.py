"""
PROBLEM: 
Consider the fraction, n/d, where n and d are positive integers. If n<d and HCF(n,d)=1, it is called a reduced proper fraction.

If we list the set of reduced proper fractions for d ≤ 8 in ascending order of size, we get:

1/8, 1/7, 1/6, 1/5, 1/4, 2/7, 1/3, 3/8, 2/5, 3/7, 1/2, 4/7, 3/5, 5/8, 2/3, 5/7, 3/4, 4/5, 5/6, 6/7, 7/8

It can be seen that there are 21 elements in this set.

How many elements would be contained in the set of reduced proper fractions for d ≤ 1,000,000?
ANSWER: 303963552391
COMPLEXITY
"""
import time
from useful_functions import test, sieve_of_eratosthenes, prime_factorize
import numpy as np
from math import ceil, gcd
# np.set_printoptions(threshold= sys.maxsize)
# np.set_printoptions(linewidth=np.inf)
# import math
# from itertools import permutations

def sieve_of_mobius(cap):
    roof = int(cap ** 0.5)
    mobius_nums = [1] * (cap + 1)
    for i in range(2,roof + 1):
        if mobius_nums[i] == 1:
            for j in range(i,cap+1, i):
                mobius_nums[j] *= -i
            for j in range(i*i,cap + 1, i*i):
                mobius_nums[j] = 0
    for i in range(2, cap + 1):
        if mobius_nums[i] == i:
            mobius_nums[i] = 1
        elif mobius_nums[i] == -i:
            mobius_nums[i] = -1
        elif mobius_nums[i] < 0:
            mobius_nums[i] = 1
        elif mobius_nums[i] > 0:
            mobius_nums[i] = -1
    return mobius_nums

def mobius_function(n, primes):
    temp = prime_factorize(n, primes)
    if np.any(temp >= 2):
        if len(primes[temp != 0]) % 2 == 0:
            return 1
        return -1
    return 0

def totient(n, primes):
    primes = primes[prime_factorize(n, primes) != 0]
    answer = n
    for prime in primes:
        answer *= (1 - 1/prime)
    return round(answer)

def totient_sum(n):
    mobius = sieve_of_mobius(n)
    answer = 1
    for i in range(1, n+1):
        answer += mobius[i] * (n // i) ** 2
    return answer // 2

def main(cap = 1_000_000):
    answer = totient_sum(cap) - 1
    return answer 


if __name__ == "__main__":
    test(main,1, )