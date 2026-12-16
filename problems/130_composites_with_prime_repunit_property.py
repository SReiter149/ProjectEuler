"""
PROBLEM: 
A number consisting entirely of ones is called a repunit. We shall define R(k) to be a repunit of length k; for example, R(6) = 111111.

Given that n is a positive integer and GCD(n, 10) = 1, it can be shown that there always exists a value, k, for which R(k) is divisible by n, and let A(n) be the least such value of k; for example, A(7) = 6 and A(41) = 5.

You are given that for all primes, p > 5, that p − 1 is divisible by A(p). For example, when p = 41, A(41) = 5, and 40 is divisible by 5.

However, there are rare composite values for which this is also true; the first five examples being 91, 259, 451, 481, and 703.

Find the sum of the first twenty-five composite values of n for which
GCD(n, 10) = 1 and n − 1 is divisible by A(n).
ANSWER:149253
COMPLEXITY:
"""
from useful_functions import test, prime_truth_table
def A(n):
    R = 11
    length = 2
    while True:
        if R%n==0:
            return length

        R *= 10
        R += 1
        length += 1 

def brute_force(num_composites = 25, prime_search = 100_000):
    primes = prime_truth_table(prime_search)
    answers = []
    n = 9
    while True:
        if n % 5 != 0:
            if (n-1) % A(n) == 0:
                if not primes[n]:
                    print(n, len(answers))
                    answers.append(n)
                    if len(answers) == num_composites:
                        return sum(answers)
        n += 2



def eligant_solution(num_composites = 25, prime_search = 100_000):
    def A(n):
        return (10**(n-1)) % (9 * n) == 1
    primes = prime_truth_table(prime_search)
    answers = []
    n = 9
    while True:
        if n % 5 != 0:
            if A(n):
                if not primes[n]:
                    print(n, len(answers))
                    answers.append(n)
                    if len(answers) == num_composites:
                        return sum(answers)
        n += 2

if __name__ == "__main__":
    # test(brute_force,1)
    # print()
    test(eligant_solution,1)

"""
NOTES:
solved initially with brute force, eligant solution is from the posts for this problem. 
"""