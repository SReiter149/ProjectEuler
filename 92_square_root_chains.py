"""
A number chain is created by continuously adding the square of the digits 
in a number to form a new number until it has been seen before.

For example,

44 → 32 → 13 → 10 → 1 → 1
85 → 89 → 145 → 42 → 20 → 4 → 16 → 37 → 58 → 89

Therefore any chain that arrives at 1 or 89 will become stuck in an endless loop. 
What is most amazing is that EVERY starting number will eventually arrive at 1 or 89.

How many starting numbers below ten million will arrive at 89?

ANSWER: 8581146
time 134 seconds
"""
import time
from useful_functions import test
# import numpy as np
# import math
# from itertools import permutations

def chain(n, list_1, list_89, combined):
    n_chain = {n}
    while True:
        if n in combined:
            if n in list_1:
                temp = list_1.union(n_chain)
                return False, temp, list_89, temp.union(list_89)
            if n in list_89:
                temp = list_89.union(n_chain)
                return True, list_1, temp, temp.union(list_1)
        n = sum([int(i)**2 for i in str(n)])
        n_chain.add(n)



def main(cap = 10_000_000):
    answer = 0
    list_1 = {1}
    list_89 = {89}
    combined = {1,89}
    for i in range(1,cap + 1):
        if i % 10_000 == 0:
            print(i)
        out, list_1, list_89, combined = chain(i, list_1, list_89, combined)
        if out:
            answer += 1
    return answer
test(main, 1)