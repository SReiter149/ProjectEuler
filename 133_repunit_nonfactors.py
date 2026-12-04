"""
PROBLEM:
A number consisting entirely of ones is called a repunit. We shall define R(k) to be a repunit of length k; for example, R(6) = 111111.

Although R(10), R(100), or R(1000) are not divisible by 17, R(10000) is divisible by 17. Yet there is no value of n for which R(10n) will divide by 19. 
In fact, it is remarkable that 11, 17, 41, and 73 are the only four primes below one-hundred that can be a factor of R(10^n).

Find the sum of all the primes below one-hundred thousand that will never be a factor of R(10^n).
ANSWER: 453647705
COMPLEXITY:
"""
from useful_functions import test, sieve_of_eratosthenes

"""def power_mod(base, exponent, mod):
    answer = 1
    while exponent > 0:
        if exponent % 2 == 1:
            answer = """

def temp():
    exponent = 1
    prime = 41
    for i in range(1, 100):
        print(exponent, pow(10, 10 ** i, 9*int(prime)))
        exponent += 1

def brute_force(cap = 100_000):
    answer = 0
    primes = sieve_of_eratosthenes(cap)
    for prime in primes:
        if pow(10, 10 ** 17, 9*int(prime)) != 1:
            answer += prime
            print(prime)
    return answer

def eligant_solution():
    pass

if __name__ == "__main__":
    # temp()
    test(brute_force,1,100_000)
    print()
    test(eligant_solution,1)

"""
NOTES:
"""