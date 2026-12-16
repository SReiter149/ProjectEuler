"""
PROBLEM: Find the number of integers 1 < n < 10^7, for which n and n + 1 have the same number of positive numbers. 
ANSWER: 986262


"""

import pdb
from usefulFunctions import factorizeNum, test, sieveOfEratosthenes, primeFactorize


def countFactors(num, primes):
    answer = 1
    i = 0
    prime = primes[i]
    while prime * prime <= num:
        count = 1
        while num % prime == 0:
            num = num // prime
            count += 1
        answer *= count
        i += 1
        prime = primes[i]
    if num > 2:
        answer *= 2
    return answer

def bruteForce(MAX):
    answer = 0
    lastFactors = 0
    for i in range(1, MAX +1 ):
        currFactors = len(factorizeNum(i))
        if currFactors == lastFactors:
            # print(i, i-1, currFactors)
            answer += 1
        lastFactors = currFactors     
    return answer


def eligantSolution(MAX):
    # computs in 146 seconds
    answer = 0 # the solution 2,3
    primes = sieveOfEratosthenes(MAX)
    print("primes aquired")
    lastFactors = 0
    for i in range(1, MAX +1):
        currFactors = countFactors(i, primes)
        if currFactors == lastFactors:
            # print(i, i-1, currFactors)
            answer += 1
        lastFactors = currFactors     
    return answer
    
def eligantSolution2(MAX):
    # solution in 3.55 seconds
    primes = sieveOfEratosthenes(int(MAX ** 0.5))
    array = [1] * (MAX + 1)
    for prime in primes:
        exp = 1
        while prime ** exp <= MAX:
            for index in range(prime ** exp, MAX + 1, prime ** exp):
                array[index] = (array[index] // exp) * (exp + 1)
            exp += 1
    answer = 0
    for i in range(1, MAX):
        if array[i] == array[i+1]:
            answer += 1
    # print(array)
    return answer

    pass

if __name__ == "__main__":
    # test(bruteForce,1, 10**5)
    # print()
    # test(eligantSolution, 1, 10 ** 4)
    test(eligantSolution2,1, 10 ** 8)

"""
about 10% of numbers work
"""