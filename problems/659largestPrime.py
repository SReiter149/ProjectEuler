import pdb
from useful_functions import sieve_of_eratosthenes, prime_factorize
import time

print("STARTING!")
def sequence(k):
    k2 = k ** 2
    n = 1
    current = 1 + k2
    for _ in range(k2 ** 2 + 4):
        # pdb.set_trace()
        next = (n+1) ** 2 + k2
        yield (n, current, next)
        n+=1
        current = next

def testValues(prime, value, nextValue):
    if value % prime == 0:
        if nextValue % prime == 0:
            return True
    return False

def largestPrime(k, primes):
    highestDivisible = 1
    for n, value, nextValue in sequence(k):
        print(n, value, nextValue)
        if (2 * n + 1) in primes:
                prime = 2 * n + 1
        # for prime in primes:
        #     if prime > 2 * n + 1:
        #         break
        #     if (2 * n + 1) % prime == 0:
                if testValues(prime, value, nextValue):
                    highestDivisible = prime
                    primes = [p for p in primes if p > highestDivisible]
                    print(n, value, nextValue)
    print(k, f"n^2 + {k}^2", highestDivisible)
    return highestDivisible

def largestPrime2(k, primes):
    x = 4 * (k ** 2) + 1
    good = []
    for prime in reversed(primes):
        if x % prime == 0:
            n = (prime - 1) // 2
            k2 = pow(k, 2, prime) 
            if (k2 + pow(n, 2, prime)) % prime == 0:
                if (k2+ pow(n+1, 2,prime)) % prime == 0:
                    # print(k, f"n^2 + {k}^2", prime)
                    good.append(prime)
                    # return prime
    print(k, f"n^2 + {k}^2", good)
    return 1
    

def test(maxN = 10_000_000):
    t1 = time.time()
    results = []
    sum = 0
    primes = list(sieve_of_eratosthenes((2 * maxN) ** 2 + 10)[1:])
    primes = [int(p) for p in primes]
    primes.append(maxN ** 3)
    inputPrimes = []
    print(f"primes done {time.time() - t1}")
    for k in range(1, maxN + 1):
        while primes[0] < ((2 * k)  ** 2 + 2):
            inputPrimes.append(primes[0])
            primes.pop(0)
        result = largestPrime2(k, inputPrimes)
        sum += result
        # results.append((k, result))
    # with open("p659.txt", "w") as f:
    #     for item in results:
    #         f.write("(" + str(item[0]) + ", " +  str(int(item[1])) + ")\n")
            # f.write(str(item) + "\n")
    print(f"time done {time.time() - t1}")
    return sum


print(test(100))


# for i in range(1,1000):
#     if (i**2 + 3)%23 == 0:
#         print((i**2 + 3, (i**2 + 3)%17, (i**2 + 3)%19 == 0))


