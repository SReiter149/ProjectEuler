"""
The number 145 is well known for the property that the sum of the factorial of its digits is equal to 145:

1! + 4! + 5! = 1 + 24 + 120 = 145

Perhaps less well known is 169, in that it produces the longest chain of numbers that link back to 169; it turns out that there are only three such loops that exist:

169 → 363601 → 1454 → 169
871 → 45361 → 871
872 → 45362 → 872

It is not difficult to prove that EVERY starting number will eventually get stuck in a loop. For example,

69 → 363600 → 1454 → 169 → 363601 (→ 1454)
78 → 45360 → 871 → 45361 (→ 871)
540 → 145 (→ 145)

Starting with 69 produces a chain of five non-repeating terms, but the longest non-repeating chain with a starting number below one million is sixty terms.
How many chains, with a starting number below one million, contain exactly sixty non-repeating terms?
ANSWER: 402
COMPLEXITY
"""
import time
from useful_functions import test
from math import factorial
# import numpy as np
# np.set_printoptions(threshold= sys.maxsize)
# np.set_printoptions(linewidth=np.inf)
# import math
# from itertools import permutations

def chain(start):
    chain = [start]
    while True:
        new_num = sum([factorial(int(i)) for i in str(chain[-1])]) 
        if new_num not in chain:
            chain.append(new_num)
        else:
            return len(chain)


def with_dict(cap=1_000_000):
    chain_lengths = {169:3, 363601:3, 1454:3, 871:2, 872:2, 45361:2,45362:2 }
    
    for start in range(cap+1):
        chain = [start]
        while True:
            new_num = sum([factorial(int(i)) for i in str(chain[-1])]) 
            if (new_num in chain):
                chain.reverse()
                for j in range(len(chain)):
                    chain_lengths[chain[j]] = j + 1
                break
            elif (new_num in chain_lengths.keys()):
                end = chain_lengths[new_num]
                chain.reverse()
                for j in range(len(chain)):
                    chain_lengths[chain[j]] = j + end + 1
                break
            chain.append(new_num)
    return len([i for i in chain_lengths.keys() if chain_lengths[i] == 60])


def chain(start):
    chain = [start]
    while True:
        new_num = sum([factorial(int(i)) for i in str(chain[-1])]) 
        if new_num not in chain:
            chain.append(new_num)
        else:
            return len(chain)


def brute_force(cap = 1_000_000):
    answer = 0
    for i in range(1, cap+1):
        if i%10_000 == 0:
            print(i)
        if chain(i) == 60:
            answer += 1
    return answer

if __name__ == "__main__":
    test(with_dict,1)