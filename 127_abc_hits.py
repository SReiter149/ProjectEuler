"""
PROBLEM: 
We shall define the triplet of positive integers (a, b, c) to be an abc-hit if:
    GCD(a, b) = GCD(a, c) = GCD(b, c) = 1
    a < b
    a + b = c
    rad(abc) < c
Find ∑c for c < 120000.
ANSWER: 18407904
COMPLEXITY:
"""
from useful_functions import test

def brute_force(C_cap = 120_000):
    answer = 0

    prime_factors = [set() for i in range(C_cap)]
    def modified_sieve():
        for i in range(2, C_cap):
            if not prime_factors[i]:
                for j in range(1, (C_cap-1)//i + 1):
                    prime_factors[i*j].add(i)
    modified_sieve()
    prime_factors[1] = {1}

    products = [0]
    for i in range(1,C_cap):
        prod = 1
        for v in prime_factors[i]: prod *= v
        products.append(prod)

    base_set = {i for i in range(2,C_cap)}
    prime_sets = {}
    for i in range(2,C_cap):
        if len(prime_factors[i]) == 1:
            prime_set = {j for j in range(i,C_cap,i)}
            prime_sets[i] = prime_set
    print(prime_sets.keys())
    print(prime_factors)

    for A in range(1,C_cap // 2):
        C_values = base_set.copy()
        if A != 1:
            for factor in prime_factors[A]:
                C_values = C_values.difference(prime_sets[factor])#always satifies rule 1
        for C in C_values:
            B = C - A #always satifies 2 and 3 and finds all combinations that work
            if products[A] * products[B] * products[C] < C:
                answer += C
                print(A,B,C)
        base_set.remove(2*A)
        base_set.remove(2*A+1)
    return answer


def eligant_solution():
    pass

if __name__ == "__main__":
    test(brute_force,1, 120000)
    print()
    test(eligant_solution,1)

"""
NOTES: figured out the restriction for 2,3 but not 1,4. 
"""