"""
PROBLEM: 
Let p_n be the nth prime: 2, 3, 5, 7, 11, ..., and let r be the remainder when (p_n−1)^n + (p_n+1)^n is divided by p_n^2.
Find the least value of n for which the remainder first exceeds 1010.
ANSWER: 21035
COMPLEXITY:
"""
from useful_functions import test, sieve_of_eratosthenes
from math import comb

def brute_force(cap = 10 ** 10):
    primes = sieve_of_eratosthenes(1_000_000)

    print(f"primes found: there are {len(primes)} of them")
    for n in range(7089, len(primes), 2):
        solution = 2*n*primes[n -1] % (primes[n -1] ** 2)
        
        if solution > cap:
            print(primes[n -1])
            return n


    pass

def eligant_solution():
    pass

if __name__ == "__main__":
    test(brute_force,1, 10**10)
    print()
    test(eligant_solution,1)

"""
NOTES:
binomial expand the terms, then add the two together and notice a lot of the terms cancel out. Notice when n is even the answer is 2, when n is odd we get interesting solutions. All terms x^3, x^5, .. get canceled out. 
"""