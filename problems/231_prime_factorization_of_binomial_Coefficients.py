from usefulFunctions import sieveOfEratosthenes
from math import log, floor
from tqdm import tqdm

# ANSWER: 7526965179680

def attempt1(n, r):
    answer = 0
    primes = sieveOfEratosthenes(n)
    for p in tqdm(primes):
        prime_count = 0
        for exp in range(1, floor(log(n, p))+1):
            divisor = p**exp 
            prime_count += (n // divisor) - ((n-r)//divisor) - (r//divisor)
        answer += p * prime_count
        # print(p, prime_count)
    return answer
        
if __name__ == '__main__':
    print(attempt1(2_000_000_000, 1_500_000_000))