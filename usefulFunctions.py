import numpy as np
import time as time
from math import log2
from tqdm import tqdm

def fermatTesting(n):
    return powersOverModulus(2, n-1, n) == 1

def fibonacci_generator():
    a = 0
    b = 1
    while True:
        temp_b = a + b
        a = b
        b = temp_b
        yield b

def countFactors(num, primes):
    answer = 1
    i = 0
    prime = primes[i]
    while prime * prime <= num:
        count = 1
        while num % prime == 0:
            num = num // prime
            count += 1
        answer *= count
        i += 1
        prime = primes[i]
    if num > 2:
        answer *= 2
    return answer

def isPrime(n, primes):
    STOP = n ** 0.5
    for prime in primes:
        if prime > STOP:
            return True
        if n % prime == 0:
            return False

def legendre(a,p):
    if a % p == 0:
        return 0
    for i in range(1,p):
        if i**2%p == a:
            return 1
    return -1

def powersOverModulus(base, power, mod):
    # Binary Expansion
    expansion = []
    remainder = power
    for i in range(int(log2(power)), -1, -1):
        if 2** i <= remainder:
            expansion.append(2**i)
            remainder -= (2**i)

    # Create power table
    power_table = [(1, base)]

    for i in range(0, int(log2(power))):
        power_table.append((power_table[-1][0] * 2,(power_table[-1][1] ** 2) % mod))

    # Final Calculation
    solution = 1
    for i in power_table:
        if i[0] in expansion:
            solution *= i[1]
            solution %= mod
    return(solution)

def test(function, repititions, *args):
    times = []
    for i in range(repititions):
        start_time = time.time()
        if args != None:
            answer = function(*args)# expects:
        else:
            answer = function()
        times.append(time.time() - start_time)
    print(f" ")
    print(f"answer: {answer}")
    print(f"minimum: {min(times)}, mean: {sum(times)/len(times)}, maximum: {max(times)}")

def totient(n, primes):
    factors = list(set(primeFactorize(n, primes)[1]))
    answer = n
    for factor in factors:
        answer *= (1 - 1/factor)
    return round(answer)

def primeTruthTable(cap:int):
    primes = [False, True] * ((cap + 1) // 2)
    if cap % 2 == 0:
        primes.append(False)
    primes[2] = True
    primes[1] = False
    for i in range(3,int(cap ** 0.5),2):
        if primes[i]:
            for j in range(2 * i, cap, i):
                primes[j] = False
    return primes

def sieveOfEratosthenes(cap:int):
    '''
    input: the max number to check if it's prime
    output: the list of primes
    '''
    if cap < 2:
        return []
        
    cap += 1
    cross_limit = int(cap**0.5)+1
    sieve = np.ones(cap//2, dtype=bool)
    for i in tqdm(range(3,cross_limit,2), desc="sieve of eratosthenes"):
        if sieve[i//2]:
            sieve[i*i//2::i] = False
    return [int(i) for i in np.r_[2, 2*np.nonzero(sieve)[0][1::]+1]]

def sigma(m, primes):
    factor_sum = 1
    factors = primeFactorize(m,primes)[0]
    for i in range(len(factors)):
        if factors[i] != 0:
            factor_sum *= (primes[i] ** (factors[i] + 1) - 1)/(primes[i] - 1)
    return factor_sum

def binarySearch(n,arr):
    arr = np.array(arr)
    if len(arr) > 1:
        length = len(arr)
        if n == arr[length//2]:
            return True
        elif n > arr[length//2]:
            return binarySearch(n, arr[arr > arr[length//2]])
        else:
            return binarySearch(n, arr[arr < arr[length//2]])
    if len(arr) == 1:
        return arr[0] == n
    return False

def factorizeNum(num):
    """
    input: number to factize
    output: the factors of the number, includes 1 and itself
    """
    cap = int(num ** 0.5)
    factors = [1, num]
    for j in range(2,cap + 1):
        if num % j == 0:
            factors.extend([j, num // j])
    factors = list(set(factors))
    factors.sort()
    return factors

def factorizeList(nums):
    '''
    input: a list containing the numbers to factor
    output: the factors of the numbers, includes 1 and itself
    '''
    #rows are the numbers, columns are the factors
    factors = {}
    for i in nums:
        temp = []
        for j in range(i+1):
            if (i) % (j+1) == 0:
                temp.append(j+1)
        factors[i] = temp
    return list(set(factors))

def primeFactorize(num, primes = None, padZeros = False):
    """
    Inputs: 
    num = the number to get the prime factors of
    primes = a list of primes to test for
    padZeros = if to pad the return of the primeCounts with zeros to be the length of primes

    RETURNS:
    primeCounts = a list of the counts of the index of the primes
    primeFactors = a list of all the prime factors

    """
    assert type(num) == int
    if primes is None:
        primes = sieveOfEratosthenes(int(num ** 0.5))
    if num == 1:
        return [1], [1]
    prime_counts = [0]
    i = 0
    factors = []
    while primes[i] <= num:
        if num % primes[i] == 0:
            num = num // primes[i]
            prime_counts[i] += 1
            factors.append(primes[i])
        else:
            i += 1
            prime_counts.append(0)
    if padZeros:
        prime_counts.extend([0] * (len(primes) - len(prime_counts)))
    return prime_counts, factors   

def isPalindrome(n):
    '''
    input: n of type list or int to check if it is a palindrome
    output: bool of if it's a palindrome or not
    '''
    if type(n) == int:
        n = list(str(n))
        forward = n.copy()
        backward = n.copy()
        backward.reverse()
    elif type(n) == list:
        forward = n.copy()
        backward = n.copy()
        backward.reverse()
        print(forward,backward)
    else:
        raise TypeError(f'not a list or int, has type {type(n)}')

    if forward == backward:
        return True
    else:
        return False

def reverse_num(n):
    """
    8.3 seconds for i in range(10_000_000)
    input: number to reverse
    output: reversed number
    """
    return int(str(n)[::-1])

def sieveOfMobius(cap):
    roof = int(cap ** 0.5)
    mobius_nums = [1] * (cap + 1)
    for i in range(2,roof + 1):
        if mobius_nums[i] == 1:
            for j in range(i,cap+1, i):
                mobius_nums[j] *= -i
            for j in range(i*i,cap + 1, i*i):
                mobius_nums[j] = 0
    for i in range(2, cap + 1):
        if mobius_nums[i] == i:
            mobius_nums[i] = 1
        elif mobius_nums[i] == -i:
            mobius_nums[i] = -1
        elif mobius_nums[i] < 0:
            mobius_nums[i] = 1
        elif mobius_nums[i] > 0:
            mobius_nums[i] = -1
    return mobius_nums

def totientSum(n):
    mobius = sieveOfMobius(n)
    answer = 1
    for i in range(1, n+1):
        answer += mobius[i] * (n // i) ** 2
    return answer / 2

def herons_formula(p1,p2,p3):
    """
    finds area given 3 points 
    where the points are in form [x,y]
    """
    L1 = ((p1[0] - p2[0]) **2 + (p1[1] - p2[1]) **2) ** 0.5
    L2 = ((p2[0] - p3[0]) **2 + (p2[1] - p3[1]) **2) ** 0.5
    L3 = ((p3[0] - p1[0]) **2 + (p3[1] - p1[1]) **2) ** 0.5

    s = 0.5 * (L1 + L2 + L3)
    
    return (s * (s-L1) * (s-L2) * (s - L3)) ** 0.5

def x_int(p1, p2):
    if p1[1] == p2[1]:
        return None
    return -1 * p1[1] * (p1[0] - p2[0]) / (p1[1] - p2[1]) + p1[0]

def y_int(p1, p2):
    if p2[0] == p1[0]:
        return None
    return (p1[1] - p2[1])/(p2[0] - p1[0]) * p2[0] + p2[1]

