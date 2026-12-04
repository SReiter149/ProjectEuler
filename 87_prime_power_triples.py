"""
PROBLEM:
The smallest number expressible as the sum of a prime square, prime cube, and prime fourth power is 28. In fact, there are exactly four numbers below fifty that can be expressed in such a way:

28 = 2^2 + 2^3 + 2^4
33 = 3^2 + 2^3 + 2^4
49 = 5^2 + 2^3 + 2^4
47 = 2^2 + 3^3 + 2^4

How many numbers below fifty million can be expressed as the sum of a prime square, prime cube, and prime fourth power?
ANSWER:
COMPLEXITY
"""
import time
from useful_functions import test, sieve_of_eratosthenes
# import numpy as np
# np.set_printoptions(threshold= sys.maxsize)
# np.set_printoptions(linewidth=np.inf)
# import math
# from itertools import permutations, enumerate


def main(cap = 50_000_000):
    primes = sieve_of_eratosthenes(int(cap**0.5))
    answer = set()

    squared = primes ** 2
    squared = squared[squared < cap]

    cubes = primes ** 3
    cubes = cubes[cubes < cap]

    fourths = primes ** 4
    fourths = fourths[fourths < cap] 

    for fourth in fourths:
        for cube in cubes[cubes < (cap - fourth)]:
            for square in squared[squared < (cap - fourth - cube)]:
                answer.add(fourth + cube + square)
    return len(answer)

if __name__ == "__main__":
    test(main,1)