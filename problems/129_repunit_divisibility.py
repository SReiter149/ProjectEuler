"""
PROBLEM: 
A number consisting entirely of ones is called a repunit. We shall define R(k) to be a repunit of length k; for example, R(6) = 111111.

Given that n is a positive integer and GCD(n, 10) = 1, it can be shown that there always exists a value, k, for which R(k) is divisible by n, and let A(n) be the least such value of k; for example, A(7) = 6 and A(41) = 5.

Find the least value of n for which A(n) first exceeds one-million.

ANSWER: 1000023
COMPLEXITY:
"""
from useful_functions import test
def A(n):
    R = 11
    length = 2
    while True:
        if R%n==0:
            return(length)
        length += 1
        R *= 10
        R += 1
        R = R % n

def brute_force(cap = 1_000_000):
    n = cap + 1
    while True:
        print(n)
        if A(n) > cap:
            return n
        if n % 10 == 3:
            n += 4
        else:
            n += 2

def eligant_solution():
    pass

if __name__ == "__main__":
    print(A(7))
    print(A(41))
    test(brute_force,1, 1_000_000)
    print()
    test(eligant_solution,1)

"""
NOTES: 
goes from 452 seconds to 0.2 seconds by adding the modulo in A(n)
"""