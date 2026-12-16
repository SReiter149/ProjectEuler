"""
PROBLEM:
Consider quadratic Diophantine equations of the form:
x2 – Dy^2 = 1
Find the value of D ≤ 1000 in minimal solutions of x for which the largest value of x is obtained.

ANSWER:
NOTES: equation is a pell equation and we are looking for the fundumental solution
COMPLEXITY
"""
import time
from useful_functions import test, sieve_of_eratosthenes
from decimal import *
from matplotlib import pyplot as plt
# import numpy as np
# np.set_printoptions(threshold= sys.maxsize)
# np.set_printoptions(linewidth=np.inf)
# import math
# from itertools import permutations, enumerate

def generate_fraction(n):
    mn = 0.0
    dn = 1.0
    a0 = int(n**0.5)
    an = int(n**0.5)
    convergents = [a0]
    while an != 2*a0:
        mn = dn*an - mn
        dn = (n - mn**2)/dn
        an = int((a0 + mn)/dn)
        convergents.append(an)
    return convergents[:-1]

def get_fraction(cf):
    numerator = 1
    denominator = cf.pop()
    while cf:
        denominator, numerator = denominator*cf.pop() + numerator, denominator
    return denominator, numerator

def main(cap = 10000000):
    primes = list(sieve_of_eratosthenes(cap))
    A03316 = [[0,0,0,0]]
    largest = 0, 0
    # for loop less than 1000
    for i in range(1, cap + 1):
        if i**0.5 % 1 != 0:
            continued_fraction = generate_fraction(i)
            if len(continued_fraction) % 2 != 0:
                denominator, numerator = get_fraction(continued_fraction.copy())
                denominator, numerator = 2*denominator**2+1, 2*denominator*numerator
            else:
                denominator, numerator = get_fraction(continued_fraction.copy())
            if denominator > largest[1]:
                if i in primes:
                    A03316.append([i, len(continued_fraction), len(continued_fraction) >= A03316[-1][1], primes.index(i)+ 1])
                else:
                    A03316.append([i, len(continued_fraction),len(continued_fraction) >= A03316[-1][1], 0])
                largest = i, denominator

    file = open('p66.txt', 'w') 
    for item in A03316:
        file.write(str(item) + "\n")
    file.close()
    return largest[0], A03316

def plot(data):
    x = [i for i in range(len(data))]
    y = [i[1] for i in data]
    z = [i[3]/10 for i in data]
    
    plt.plot(x,y, c= 'blue')
    plt.plot(x,z, c= 'red')
    plt.show()


if __name__ == "__main__":
    answer, data = main(300_000)
    plot(data)
