"""
PROBLEM
ANSWER:756872327473
COMPLEXITY
"""
import time
from useful_functions import test
from decimal import Decimal, localcontext
from math import floor, ceil, gcd
# import numpy as np
# np.set_printoptions(threshold= sys.maxsize)
# np.set_printoptions(linewidth=np.inf)
# import math
# from itertools import permutations, enumerate

"""
throught process: 
X = blue balls
Y = total balls
created equation seen below, noticed it was a hyperbola
finding the limit of the derivative with respect to x
found that the line y = √2*x is a good approximations as limit x --> infinity
then knowing its also a diophantine equation 

I found the first couple of solutions to the equation which were:
[(15, 21), (85, 120), (493, 697), (2871, 4060), (16731, 23661), (97513, 137904), (568345, 803761)]

I noticed that: 
21/15 simplifies to 7/3 and 15=3*5
120/85 simplifies to 24/17 and 85 = 5*17
697493 simplifies to 41/29 and 493 = 17*29
4060/2871 simplifies to 140/99 and 2871 = 29 * 99

the pattern continues where the next denominator is the product of the simplified denominator times some odd number
then the numberator is just the closest approximation of √2 less than √2

the multipliers are: [5, 17, 29, 99, 169, 577, 985, 3363, 5741, 19601, 33461, 114243, 195025, 665857]
https://oeis.org/A079496

Though this solution works, I don't see how these how these multipliers come about at all, and this is the part that is confusing me. 
"""

def equation(x,y):
    return (2 * (x**2 - x) == y**2 - y)

def brute_force(min_y = 10**12):

    y = min_y
    while True:
        x_under = int(y / root2)
        x_over = x_under + 1
        if equation(x_over, y):
            return x_over, y 
        # print(f"under {x_under}, over {x_over}, y {y}")
        y += 1 

def recursiveish(floor = 10** 12):
    with localcontext() as ctx:
        ctx.prec = 25
        root2 = Decimal(2).sqrt()
    solutions = [[15, 21]]
    simplified_denom = 5
    while solutions[-1][1] < floor:
        next_denom = solutions[-1][0]

        next_denom += 2* simplified_denom
        guess_numerator = int(next_denom * root2)
        while equation(next_denom, guess_numerator) == False:
            next_denom += 2* simplified_denom
            guess_numerator = int(next_denom * root2)
        simplified_denom = next_denom // gcd(guess_numerator, next_denom)
        print(gcd(guess_numerator, next_denom))
        solutions.append([next_denom, guess_numerator])
    return solutions[-1][0], solutions

def final_solution(floor = 10 ** 12):
    sequence = [1,1]
    solutions = []
    for i in range(20):
        sequence.append(4 * sequence[-1] - sequence[-2])
        sequence.append(2 * sequence[-1] - sequence[-2])

    with localcontext() as ctx:
        ctx.prec = 25
        root2 = Decimal(2).sqrt()
    
    i = 0
    disks = 0
    while disks < floor:
        blues = sequence[i] * sequence[i+1]
        disks = int(blues * root2)
        i += 1
        solutions.append([blues, disks])
        print(disks // sequence[i - 1])
    return solutions[-1][0]

        
        
#[(15, 21), (85, 120), (493, 697), (2871, 4060), (16731, 23661), (97513, 137904), (568345, 803761)]
if __name__ == "__main__":
    test(final_solution, 1, 10**12)