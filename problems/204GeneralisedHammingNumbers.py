"""
answer: 2944730
time: 9.4
"""

from usefulFunctions import sieveOfEratosthenes
import time

MAX = 10 ** 9
B = 100



def attempt2(MAX, B):
    primes = sieveOfEratosthenes(B)

    hammingNumbers = set(primes)
    lastRound = primes
    while lastRound:
        currentRound = set()
        for prime in primes:
            for hammingNumber in lastRound:
                if hammingNumber * prime <= MAX:
                    hammingNumbers.add(hammingNumber * prime)
                    currentRound.add(hammingNumber * prime)
        lastRound = currentRound.copy()
    hammingNumbers.add(1)
    return len(hammingNumbers)

def attempt1(MAX, B):
    primes = sieveOfEratosthenes(MAX)
    primes = [prime for prime in primes if prime >B]

    HammingNumbers = [1] * (MAX + 1)
    HammingNumbers[0] = 0
    for prime in primes:
        print(prime)
        for i in range(1, (MAX//prime)+1):
            HammingNumbers[prime * i] = 0
    return (sum(HammingNumbers))
        
t1 = time.time()
print(attempt2(MAX, B))
print(time.time() - t1)