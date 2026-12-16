"""
PROBLEM: 
Euler's Totient function, φ(n) [sometimes called the phi function], is used to determine the number of positive numbers less than or equal to n which are relatively prime to n. For example, as 1, 2, 4, 5, 7, and 8, are all less than nine and relatively prime to nine, φ(9)=6.
The number 1 is considered to be relatively prime to every positive number, so φ(1)=1.

Interestingly, φ(87109)=79180, and it can be seen that 87109 is a permutation of 79180.

Find the value of n, 1 < n < 10^7, for which φ(n) is a permutation of n and the ratio n/φ(n) produces a minimum.
ANSWER:
COMPLEXITY
"""
import time
from useful_functions import test, prime_factorize, totient, sieve_of_eratosthenes
# import numpy as np
# np.set_printoptions(threshold= sys.maxsize)
# np.set_printoptions(linewidth=np.inf)
# import math
# from itertools import permutations, enumerate

def totient_sieve(n):
    totients = [1 for i in range(2,n+1)]
    totients = list(range(0,n+1))
    for i in range(2, len(totients)):
        if totients[i] == i:
            totients[i] -= 1
            multiple = (1 - 1/i)
            for j in range(2*i,len(totients), i):
                totients[j] *= multiple
                totients[j] = round(totients[j])
    return totients

def main(cap = 10**7):
    answer = [0, 100]
    primes = sieve_of_eratosthenes(int(2 * cap ** 0.5))
    primes = primes[primes > 0.5 * cap ** 0.5]
    print(primes)
    totients = totient_sieve(cap)
    print("totients done")
    for i in range(2,cap):
        listed_totient = list(str(totients[i]))
        listed_totient.sort()
        listed_int = list(str(i))
        listed_int.sort()
        if listed_totient == listed_int:
            if i/totients[i] < answer[1]:
                answer = [i, i/totients[i]]
    return answer

if __name__ == "__main__":
    test(main,1)