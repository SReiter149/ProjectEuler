"""
PROBLEM:
Consider the divisors of 30: 1,2,3,5,6,10,15,30.
It can be seen that for every divisor d of 30, d+30/d is prime.

Find the sum of all positive integers n not exceeding 100 000 000
such that for every divisor d of n, d+n/d is prime.

ANSWER:1739023853137
COMPLEXITY
"""
import time
from useful_functions import test, sieve_of_eratosthenes, factorize_num, prime_factorize
from itertools import combinations
import numpy as np
import math
# np.set_printoptions(threshold= sys.maxsize)
# np.set_printoptions(linewidth=np.inf)
# import math
# from itertools import permutations, enumerate


def brute_force(cap = 100_000_000):
    primes = sieve_of_eratosthenes(cap + 2)
    answers = []
    for number in range(1,cap):
        factors = factorize_num(number)
        answers.append(number)
        for i in range(len(factors) // 2 + 1):
            if factors[i] + factors[-(i + 1)] not in primes:
                answers.remove(number)
                break
    return sum(answers)

def brute_force2(cap = 100_000_000):
    primes = sieve_of_eratosthenes(cap + 2)
    answers = []
    for number in range(1,cap):
        factors = factorize_num(number)
        temp = [factors[i] + factors[-(i + 1)] in primes for i in range(len(factors) // 2 + 1)]
        if all(temp) == True:
            print(number, sum(answers))
            answers.append(number)
    return sum(answers)



def eligant_solution(cap = 100_000_000):
    start_time = time.time()

    primes_list = np.zeros(cap + 1, dtype = bool)
    primes = sieve_of_eratosthenes(cap)
    for prime in primes:
        primes_list[prime] = True
    print(f"primes done {time.time() - start_time}")

    checks = np.array([prime -1 for prime in primes])
    squares = [i ** 2 for i in primes[primes < (cap ** 0.25)]]
    for square in squares:
        checks = checks[checks % square != 0]
        print(f"found the checks no {square}'s! There are {checks.shape[0]} of them, the sum is {sum(checks)}")
    checks = checks[np.isin(checks // 2 + 2,primes)]
    print(f"simplifing done {checks.shape}, time = {time.time() - start_time}")

    answer = 0
    for number in checks:
        is_valid = True
        
        for d in range(2, int(math.sqrt(number)) + 1):
            if number % d != 0 or primes_list[d + number//d] == True:
                is_valid = False
                break
        if is_valid:
            answer += number

    return answer



if __name__ == "__main__":
    number = 100_000_000
    test(eligant_solution,1, number)