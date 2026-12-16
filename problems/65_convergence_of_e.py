"""
PROBLEM: /var/folders/lf/fs2d2sn14lzf8ns86zlnrypr0000gq/T/TemporaryItems/NSIRD_screencaptureui_PwgMgN/Screenshot 2022-12-01 at 9.35.18 AM.png
ANSWER:
COMPLEXITY
"""
import time
from useful_functions import test
from math import gcd
# import numpy as np
# np.set_printoptions(threshold= sys.maxsize)
# np.set_printoptions(linewidth=np.inf)
# import math
# from itertools import permutations

def formula1(numerator, denominator, new_number):
    return numerator * new_number, denominator * new_number + 1

def formula2(numerator, denominator, new_number):
    return denominator, numerator * new_number

def brute_force(cap = 100):
    multipliers = [1 for i in range(cap-1)]
    for i in range((cap)//3):
        multipliers[3 * i + 1] = (i+1) * 2

    numerators = [2,3]
    for i in range(1, len(multipliers)):
        numerators.append(multipliers[i] * numerators[i] + numerators[i-1])

    return sum([int(i) for i in str(numerators[-1])])

def function(i,prev_numerator, prev_denominator):
    numerator = i**3*prev_denominator**2 + 4*i**2*prev_denominator**2 + i**2*prev_denominator*prev_numerator + 4*i*prev_numerator + 3*i*prev_denominator**2 + 3*i*prev_numerator*prev_denominator+2*prev_numerator*prev_denominator
    denominator = i**2*prev_denominator*prev_numerator + i*prev_numerator*prev_denominator + i*prev_denominator**2 + 2*i*prev_numerator*prev_denominator + 2*prev_numerator*prev_denominator + 2*prev_denominator**2
    divisor = gcd(numerator,denominator)
    return numerator//divisor, denominator//divisor
def main():
    numerator = 1
    denominator = 1
    for i in range(2,668,2):
        numerator, denominator = function(i, numerator, denominator)
        print(i)
    print(numerator, denominator)
    return sum([int(j) for j in str(numerator + 2*denominator)])

if __name__ == "__main__":
    test(brute_force,1)