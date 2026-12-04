from useful_functions import sieve_of_eratosthenes, test, powers_over_modulus
from math import gcd
from functools import reduce
from numpy.random import randint
# -238,850


def single_rubin_miller(a,q,n):
    x = powers_over_modulus(a,q,n)
    if x == 1 or x == n-1:
        return True
    for i in range(q-1):
        x = powers_over_modulus(x,2,n)
        if x == 1:
            return False
        if x == n-1:
            return True

def rubin_Miller_test(n, selecions = 100):
    q = n - 1
    i = 0
    while q%2 == 0:
        q = q//2
        i += 1
    
    for iteration in range(0,selecions):
        a = randint(2,n-2)
        if single_rubin_miller(a,q,n) == False:
            return False
    return True
 
def fermat_testing(n):
    return powers_over_modulus(2, n-1, n) == 1

def is_prime(n, primes):
    STOP = n ** 0.5
    for prime in primes:
        if prime > STOP:
            return True
        if n % prime == 0:
            return False

def p146(MAX_n = 150_000_000):
    sum = 0
    acceptableN = [10]
    for a in range(0,MAX_n,210):
        for b in [10,80, 130, 200]:
            n = a + b #acceptable answers 2,3,5,7 mod
            if (n % 11 in [1,4,5,6,7,10]):
                if (n % 13 in [1,3,4,9,10,12]):
                    acceptableN.append(n)
    print("acceptable N found")
    for n in acceptableN:
        square_n = n ** 2
        if fermat_testing(square_n + 1):
            if fermat_testing(square_n + 3):
                if fermat_testing(square_n + 7):
                    if fermat_testing(square_n + 9):
                        if fermat_testing(square_n + 13):
                            if fermat_testing(square_n + 27):
                                if not fermat_testing(square_n + 19):
                                    if not fermat_testing(square_n + 21):
                                        sum += n
    return sum


def main():
    # print(p146(10_000))
    test(p146, 1, 150_000_000)


if __name__ == "__main__":
    main()