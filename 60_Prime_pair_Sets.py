"""
The primes 3, 7, 109, and 673, are quite remarkable. 
By taking any two primes and concatenating them in any order the result will always be prime. 
For example, taking 7 and 109, both 7109 and 1097 are prime. 
The sum of these four primes, 792, represents the lowest sum for a set of four primes with this property.

Find the lowest sum for a set of five primes for which any two primes concatenate to produce another prime.

ANSWER: 26033
COMPLEXITY O(n^2) ?? 
"""

from useful_functions import test, sieve_of_eratosthenes, binary_search
import math

def concat(x, y):
    a = int(math.log10(y))
    return int(x*10**(1+a)+y)

def check(a,b,primes):
    if concat(a,b) not in primes:
        return False
    if concat(b,a) not in primes:
        return False
    return True

def main(cap = 10_000, limit = 5):
    big_primes = sieve_of_eratosthenes(cap**2) #0.6 seconds
    small_primes = set(big_primes[big_primes <= cap])
    big_primes = set(big_primes)

    primes_list = [[i for i in small_primes if i % 3 == 1], [i for i in small_primes if i % 3 == 2]]
    answers = []
    for prime_list in primes_list:    
        for a in prime_list:
            current_set = {a}
            for b in prime_list:
                flag = True
                for x in current_set:
                    if check(b,x,big_primes) == False:
                        flag = False
                if flag:
                    current_set.add(b)
            if len(current_set) >= limit:
                if current_set not in answers:
                    answers.append(current_set)
    return min([sum(i) for i in answers]) 

if __name__ == "__main__":
    test(main, 10)