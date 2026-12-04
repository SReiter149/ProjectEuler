"""
PROBLEM: 
Consider the consecutive primes p1 = 19 and p2 = 23. It can be verified that 1219 is the smallest number such that the last digits are formed by p1 whilst also being divisible by p2.

In fact, with the exception of p1 = 3 and p2 = 5, for every pair of consecutive primes, p2 > p1, there exist values of n for which the last digits are formed by p1 and n is divisible by p2. Let S be the smallest of these values of n.

Find ∑ S for every pair of consecutive primes with 5 ≤ p1 ≤ 1000000.
ANSWER: 18613426663617118
COMPLEXITY:
"""
from useful_functions import test, sieve_of_eratosthenes
from math import log10 as log
from math import ceil

def brute_force(cap = 1_000_000):
    answer = 0
    i = 3
    primes = sieve_of_eratosthenes(int(cap * 1.2))
    while primes[i + 1] <= cap:
        p1 = primes[i]
        p2 = primes[i + 1]
        n = 1
        while True:
            S = n * 10 ** ceil(log(p1)) + p1
            if (S) % p2 == 0:
                print(p1, p2, S)
                answer += S
                break
            n += 1
        i += 1
    return answer

def brute_force(cap = 1_000_000):
    answer = 0
    i = 3
    primes = sieve_of_eratosthenes(int(cap * 1.2))
    while primes[i + 1] <= cap:
        p1 = primes[i]
        p2 = primes[i + 1]
        n = 1
        while True:
            S = n * 10 ** ceil(log(p1)) + p1
            if (S) % p2 == 0:
                print(p1, p2, n, S, S/p2)
                answer += S
                break
            n += 1
        i += 1
    return answer

def eligant_solution(cap = 1_000_000):
    primes = sieve_of_eratosthenes(int(cap * 1.2))
    primes = primes[2:]
    answer = 0
    for i in range(len(primes)):
        p1 = int(primes[i])
        p2 = int(primes[i + 1])
        if p1 > cap:
            break
        k = 10 ** ceil(log(p1))
        m = -p1 * (pow(k,p2-2,p2)) % p2
        n = m * k + p1
        answer += n
        print(m,n)
    return answer

if __name__ == "__main__":
    # test(brute_force,1, 200)
    # print()
    test(eligant_solution,1,)

"""
NOTES:
"""