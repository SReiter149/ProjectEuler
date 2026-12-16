"""
PROBLEM:
In the following equation x,y, and n are positive integers. 1/x + 1/y = 1/n

What is the least value of n for which the number of distinct solutions exceeds 4 million?
ANSWER:
COMPLEXITY:
"""
from useful_functions import test, sieve_of_eratosthenes
import numpy as np
from math import log2, log10

def brute_force():
    pass


def eligant_solution(cap = 4_000_000):
    # cap must be even
    primes = sieve_of_eratosthenes(cap * 200)
    prime_adds = list(primes).copy()
    def prime_factorize(num):
        if num == 1:
            return [1]
        prime_counts = np.zeros_like(primes[primes <= num])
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
            differences.append((n- max_n[-1],(n- max_n[-1])/add))
            # square = 2
            # while square ** 2 < (n- max_n[-1])/add:
            #     if (n- max_n[-1])/add % square ** 2 == 0:
            #         add *= square
            #     square += 1

            max_n.append(n)
            if max_n[-1] % prime_adds[0] == 0:
                add *= prime_adds.pop(0)
            print(max_solutions, max_n[-1])
            if solutions > cap:
                print(differences)
                return n
        n += add

def eligant_solution2(cap = 4_000_000):
    num_primes = int(log2(cap ** 0.5)) + 1
    primes = sieve_of_eratosthenes(int(log2(cap ** 0.5) ** 2))
    print(num_primes, primes)
    array = [3,3,4,1,1,1,1,1,1,1]
    
    print((np.prod(np.array(array) * 2 +1) +1)//2)
    answer = 1
    for i in range(len(array)):
        answer *= primes[i] ** array[i]
    print(answer, answer < 20216497405104000)

if __name__ == "__main__":
    # test(brute_force,1)
    # print()
    test(eligant_solution2,1)

"""
NOTES:
"""