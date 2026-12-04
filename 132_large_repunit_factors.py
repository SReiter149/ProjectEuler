"""
PROBLEM: Find the sum of the first forty prime factors of R(10^9).
ANSWER: 843296
COMPLEXITY:
"""
from useful_functions import test, sieve_of_eratosthenes

def power_mod(base, exponent, modulus = False):
    if exponent == 0:
        return 1
    elif exponent % 2 == 0:
        if modulus:
            return power_mod(base ** 2, exponent / 2) % modulus
        return power_mod(base ** 2, exponent / 2)
    else:
        if modulus:
            return base * power_mod(base ** 2, (exponent - 1) // 2) % modulus
        return base * power_mod(base ** 2, (exponent - 1) // 2)

def brute_force(power = 10 ** 9, num_primes = 40):
    factors = []
    prime_index = 0
    primes = sieve_of_eratosthenes(2_000_000)
    for prime in primes:
        if power_mod(10, power, 9*int(prime)) == 1:
            factors.append(prime)
            print(primes[prime_index])
        prime_index += 1
    factors = sorted(factors)
    print(len(factors))
    print(factors[0:10])
    return sum(factors[0:num_primes])


def eligant_solution(power = 10 ** 9, num_primes = 40):
    factors = []
    prime_index = 0
    primes = sieve_of_eratosthenes(2_000_000)
    for prime in primes:
        if pow(10, power, 9*int(prime)) == 1:
            factors.append(prime)
            print(primes[prime_index])
        prime_index += 1
    factors = sorted(factors)
    print(len(factors))
    print(factors[0:10])
    return sum(factors[0:num_primes])

if __name__ == "__main__":
    # print(binary_power(3,4))
    test(eligant_solution,1)
    test(brute_force,1,)


"""
NOTES: Same method, but found that the pow function in python does it so much faster and more efficiently so that works betters. 
"""