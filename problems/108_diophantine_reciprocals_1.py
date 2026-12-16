"""
PROBLEM:
In the following equation x,y, and n are positive integers. 1/x + 1/y = 1/n

What is the least value of n for which the number of distinct solutions exceeds one-thousand?
ANSWER: 180180
COMPLEXITY:
"""
from useful_functions import test, sieve_of_eratosthenes
import numpy as np

def brute_force(cap = 1_000):
    # cap must be even
    primes = list(sieve_of_eratosthenes(100 * cap))
    add = primes.pop(0)    
    max_solutions, max_n = 0,[0]
    n = 0 #cap
    while True:
        solutions = 1
        for x in range(n+1,2*n):
            y = x*n/(x-n)
            if y % 1 == 0:
                solutions += 1
        if solutions > max_solutions:
            max_solutions = solutions
            max_n.append(n)
            if max_n[-1] % primes[0] == 0:
                add *= primes.pop(0)
            if solutions > cap:
                print(max_n)
                return n
        n += add

def eligant_solution(cap = 1000):
    # cap must be even
    primes = sieve_of_eratosthenes(cap * 1000)
    prime_adds = list(primes).copy()
    def prime_factorize(num):
        if num == 1:
            return [1]
        prime_counts = np.zeros_like(primes[primes < num])
        i = 0
        while primes[i] <= num:
            if num % primes[i] == 0:
                num = num // primes[i]
                prime_counts[i] += 1
            else:
                i += 1
        return prime_counts
    add = prime_adds.pop(0)    
    max_solutions, max_n = 0,[0]
    n = 0 #cap
    differences = []
    while True:
        solutions = (np.prod(prime_factorize(n) * 2 + 1) + 1) //2
        if solutions > max_solutions:
            max_solutions = solutions
            differences.append(n- max_n[-1])
            print(max_solutions, n)
            max_n.append(n)
            if max_n[-1] % prime_adds[0] == 0:
                add *= prime_adds.pop(0)
            if solutions > cap:
                return n
        n += add
    pass

if __name__ == "__main__":
    # test(brute_force,1, 10_000)
    # print()
    test(eligant_solution,1, 1_000_000)

"""
NOTES:
"""