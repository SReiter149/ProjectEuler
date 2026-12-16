"""
PROBLEM: 
There are some prime values, p, for which there exists a positive integer, n, such that the expression n3 + n2p is a perfect cube
ANSWER:
COMPLEXITY:
"""
from useful_functions import test, sieve_of_eratosthenes, prime_truth_table
def is_cube(n):
    return round(n ** (1/3)) ** 3 == n
def brute_force(cap = 1_000_000):
    primes = sieve_of_eratosthenes(cap)
    answer = 0
    last_n = 1
    for p in primes:
        for n in range(last_n,int(cap ** 0.5)):
            if is_cube(p+n ** 3):
                print(n,p,n ** 9 + n ** 6 * p)
                answer += 1
                last_n = n
                break
    return answer

def eligant_solution(cap = 1_000_000):
    primes = prime_truth_table(cap)
    answer = 0
    n = 1
    calcuation = (n+1) ** 3 - n ** 3
    while  calcuation< cap:
        if primes[calcuation]:
            print(n)
            answer += 1
        n += 1
        calcuation = (n+1) ** 3 - n ** 3
    return answer

if __name__ == "__main__":
    # test(brute_force,1, 1_000_000) # 135 seconds
    print()
    test(eligant_solution,1) # 0.06 seconds

"""
NOTES:
"""