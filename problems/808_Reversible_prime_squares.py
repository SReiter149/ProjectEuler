"""
PROBLEM:
Both 169 and 961 are the square of a prime. 169 is the reverse of 961.

We call a number a reversible prime square if:

It is not a palindrome, and
It is the square of a prime, and
Its reverse is also the square of a prime.
169 and 961 are not palindromes, so both are reversible prime squares.

Find the sum of the first 50 reversible prime squares.
ANSWER:3807504276997394
COMPLEXITY
"""
import time
from useful_functions import test, sieve_of_eratosthenes
# import numpy as np
# np.set_printoptions(threshold= sys.maxsize)
# np.set_printoptions(linewidth=np.inf)
# import math
# from itertools import permutations, enumerate


def main():
    primes = sieve_of_eratosthenes(40_000_000)
    answers = []
    for prime in primes:
        listed_square = list(str(prime ** 2))
        reversed_square = listed_square.copy()
        reversed_square.reverse()

        if reversed_square != listed_square:
            reversed = int("".join(reversed_square))
            if reversed ** 0.5 % 1 == 0:
                if int(reversed ** 0.5) in primes:
                    answers.append(prime ** 2)
                    if len(answers) == 50:
                        return sum(answers), answers
    return len(answers), answers
if __name__ == "__main__":
    test(main,1)