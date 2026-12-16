from usefulFunctions import sieveOfEratosthenes, totient, powersOverModulus
from tqdm import tqdm 
# from math import pow

# ANSWER: 139602943319822

def attempt1(n = 10**8):
    primes = sieveOfEratosthenes(n)[2:]

    print(f"first prime {primes[0]}")
    print(f"last prime {primes[-1]}")

    answer = 0
    for p in tqdm(range(len(primes))):
        prime = primes[p]
        # calculate sum_k=1^5 (p-k)! mod(p)
        # 1 + (p-4) + (p-4)(p-3) + ... + (p-4)(p-3)(p-2)(p-1) mod p = 9 mod p

        factorial = 1
        for i in range(1, (prime - 5) // 2 + 1):
            factorial *= i
            factorial %= prime
        
        factorial *= -factorial
        factorial *= 9
        factorial %= prime

        if prime == 7:
            print(f"term for prime = 7, {factorial}")
        answer += factorial

        if prime == 97:
            print(f"the answer so far when we are at p = 97 is {answer}")

    print(f"the final answer is {answer}")

def attempt2(n = 10**8):
    """
    recall that fermat's little theorem says that a^(p-1) = 1 mod p 
    for all a ≠ p. So We can say that a^-1 = p^(p-2) mod p
    """

    primes = sieveOfEratosthenes(n)[2:]
    print(f"first prime {primes[0]}")
    print(f"last prime {primes[-1]}")

    answer = 0
    for p in tqdm(range(len(primes))):
        prime = primes[p]
        term_sum = 0 

        term1 = prime - 1 # start with the (p-1)! term
        term_sum += term1

        # (p-2)! = (p-1)! * (p-2)^-1 = (p-1) * (p-2)^-1 = (p-1) * (p-2)^(p-2) mod p
        inverse2 = powersOverModulus(prime - 1, prime - 2, mod = prime)
        term2 = (prime - 1) * inverse2
        term_sum += term2

        inverse3 = powersOverModulus((prime - 1) * (prime - 2), prime - 2, mod = prime)
        term3 = (prime - 1) * inverse3
        term_sum += term3 

        inverse4 = powersOverModulus((prime - 1) * (prime - 2) * (prime - 3), prime - 2, mod = prime)
        term4 = (prime - 1) * inverse4
        term_sum += term4 

        inverse5 = powersOverModulus((prime - 1) * (prime - 2) * (prime - 3) * (prime - 4), prime - 2, mod = prime)
        term5 = (prime - 1) * inverse5
        term_sum += term5 

        answer += term_sum % prime

        if prime == 7:
            print(f"for p = 7, the inverses are {(inverse2, inverse3, inverse4, inverse5)}")
            print(f"for p = 7, here are the terms {(term1 % prime, term2 % prime, term3 % prime, term4 % prime , term5 % prime)}")
            assert (term1 % prime, term2 % prime, term3 % prime, term4 % prime , term5 % prime) == (6,1,3,6,2)

        if prime == 97:
            print(f"answer at p = 97: {answer}")
            assert answer == 480

    print(f"the final answer is {answer}")
    return answer

def experiment():
    """
    this seems to show that (p-1)! mod p = (p-1)
    So actually all I need now is (p-2)^-1 and ((p-2)(p-3))^-1 ... 
    In general (p-k)! = (p-1) * ((p-2)(p-3)...(p-k))^-1 mod p
    """
    primes = sieveOfEratosthenes(10**2)[2:]

    for prime in primes:
        factorial = 1
        for i in range(1, prime):
            factorial *= i 
            factorial %= prime 
        
        print(f"(p-1)! mod p = {factorial} with p = {prime}")

def experiment2():
    """
    checking to make sure that my memory of fermats little theorem is correct
    """
    for prime in [5,7,11,13,17,23]:
        for i in range(1, prime):
            assert powersOverModulus(i, prime - 1, prime) == 1

if __name__ == "__main__":
    # experiment2()
    assert attempt2(10 ** 8) == 139602943319822