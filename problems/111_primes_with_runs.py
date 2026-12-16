"""
PROBLEM: 
M(n,d) = maximum number of repeated digits for an n-digit prime where d is the repeated digits
N(n,d) = the number of such primes
S(n,d) = the sum of these primes

Find the sum of S(10, d) for d 0 - 9
ANSWER:
COMPLEXITY:
"""
from useful_functions import test, sieve_of_eratosthenes
from itertools import combinations


def brute_force(length = 10, prime_file = "files/primes.txt"):
    primes = sieve_of_eratosthenes(int((10 ** (length//2 + 1))))
    def is_prime(n):
        for prime in primes:
            if n % prime == 0:
                return False
        return True
    
    num_combos = [[i] for i in range(0,10)]
    completed_number = [[] for i in range(10)]
    for number_digits in range(length -1,length - 3,-1):
        for repeated_digit in range(0,10):
            if completed_number[repeated_digit] == []:
                for locations in combinations(range(length), length - number_digits):
                    for combo in num_combos:
                        number = [repeated_digit] * length
                        for i in range(len(locations)):
                            number[locations[i]] = combo[i]
                        if number[0] != 0:
                            number = int("".join([str(i) for i in number]))
                            if is_prime(number):
                                print(number)
                                completed_number[repeated_digit] += [number]
                print(len(completed_number), completed_number[repeated_digit])
        num_combos = [i + [j] for j in range(0,10) for i in num_combos]
    answer = 0
    for repeated_primes in completed_number:
        answer += sum(set(repeated_primes))
    return answer

def eligant_solution():
    pass

if __name__ == "__main__":
    test(brute_force,1, 10)
    # print()
    # test(eligant_solution,1)

"""
NOTES:
"""