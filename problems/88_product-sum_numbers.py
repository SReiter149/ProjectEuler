"""
PROBLEM:
A natural number, N, that can be written as the sum and product of a given set of at least two natural numbers, {a1, a2, ... , ak} is called a product-sum number. For a given set of size, k, we shall call the smallest N with this property a minimal product-sum number. What is the sum of all the minimal product-sum numbers for 2≤k≤12000?
ANSWER:
COMPLEXITY:
"""
from useful_functions import test
from functools import cache
import numpy as np

def accel_asc(n,):
    a = [0 for i in range(n + 1)]
    k = 1
    y = n - 1
    while k != 0:
        x = a[k - 1] + 1
        k -= 1
        while 2 * x <= y:
            a[k] = x
            y -= x
            k += 1
        l = k + 1
        while x <= y:
            a[k] = x
            a[l] = y
            yield a[:k + 2]
            x += 1
            y -= 1
        a[k] = x + y
        y = x + y - 1
        yield a[:k + 1]

def good_numbers(n,cap):
    lengths = []
    for partition in accel_asc(n):
        if np.prod(partition) == n:
            if len(partition) <= cap:
                lengths.append(len(partition))
    return set(lengths)

@cache
def factorize_num(num):
    """
    input: number to factize
    output: the factors of the number, includes 1 and itself
    """
    cap = int(num ** 0.5) + 1
    factors = [num]
    for j in range(2,cap):
        if num % j == 0:
            factors.extend([j, num // j])
    factors = list(set(factors))
    factors.sort()
    return factors
@cache
def good_numbersv2(og_num, new_num, Product, Sum, count):
    partitions = []
    if Product > og_num or Sum > og_num:
        return []
    if Sum == og_num and Product == og_num:
        return [count]
    if new_num == 1:
        return [count + (og_num - Sum)]


    factors = factorize_num(new_num)
    for factor in factors:
        partitions += good_numbersv2(og_num, new_num // factor, Product * factor, Sum + factor, count + 1)

    return set(partitions)

def brute_force(cap = 12_000):
    MAX_VALUE = 99999
    k = [MAX_VALUE] * (cap + 1)
    for i in range(4, cap * 2 + 1):
        for length in good_numbersv2(i, i, 1, 0, 0):
            if length < cap:
                k[length] = min(i, k[length])
    return sum(set(k[2:cap]))


# Don't actually understand this solution
def eligant_solution(cap = 12_000):
    def recurse(p, s, n, start):
        k = n + p - s
        if k > cap: return
        if p < N[k]: N[k] = p
        for x in range(start, 2*cap//p+1):
            recurse(p*x, s+x, n+1, x)
    N = [3*cap] * (cap+1)
    recurse(1, 0, 0, 2)
    print(sum(set(N[2:])))

if __name__ == "__main__":
    # test(brute_force,1, 12000)
    # print()
    test(eligant_solution,1)

"""
NOTES:
"""