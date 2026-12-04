"""
Euler's Totient function, φ(n) [sometimes called the phi function], is used to determine the number of numbers less than n which are relatively prime to n. For example, as 1, 2, 4, 5, 7, and 8, are all less than nine and relatively prime to nine, φ(9)=6.

n	Relatively Prime	φ(n)	n/φ(n)
2	1	1	2
3	1,2	2	1.5
4	1,3	2	2
5	1,2,3,4	4	1.25
6	1,5	2	3
7	1,2,3,4,5,6	6	1.1666...
8	1,3,5,7	4	2
9	1,2,4,5,7,8	6	1.5
10	1,3,7,9	4	2.5
It can be seen that n=6 produces a maximum n/φ(n) for n ≤ 10.

Find the value of n ≤ 1,000,000 for which n/φ(n) is a maximum
ANSWER:
COMPLEXITY
"""
import time
from useful_functions import test, prime_factorize, sieve_of_eratosthenes
import numpy as np
import math
# np.set_printoptions(threshold= sys.maxsize)
# np.set_printoptions(linewidth=np.inf)
# import math
# from itertools import permutations

def phi(n, primes):
    factors = prime_factorize(n, primes) 
    factors = primes[np.nonzero(factors)]

    if n % 2 == 1:
        relatively_prime = list(range(1,n))
        for factor in factors:
            for i in range(factor, n, factor):
                if i in relatively_prime:
                    relatively_prime.remove(i)
    else:
        relatively_prime = list(range(1,n, 2))
        for factor in factors[1:]:
            for i in range(factor, n, factor):
                if i in relatively_prime:
                    relatively_prime.remove(i)
    return relatively_prime

def main(cap = 1_000_000):
    primes = sieve_of_eratosthenes(int(cap ** 0.5))
    answers = [primes[0]]
    while answers[-1] < cap:
        answers.append(answers[-1] * primes[len(answers)])
    return answers[-2]

if __name__ == "__main__":
    for i in range(20):
        test(main,1, 10**i)