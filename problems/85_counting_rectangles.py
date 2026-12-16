"""
PROBLEM: 
By counting carefully it can be seen that a rectangular grid measuring 3 by 2 contains eighteen rectangles:
Although there exists no rectangular grid that contains exactly two million rectangles, 
find the area of the grid with the nearest solution.

ANSWER: 2772
COMPLEXITY
"""
import time
from useful_functions import test
from math import floor, ceil
# import numpy as np
# np.set_printoptions(threshold= sys.maxsize)
# np.set_printoptions(linewidth=np.inf)
# import math
# from itertools import permutations

def count_rectangles(m,n):
    return (m*(m+1)*n*(n+1))//4

def main(cap = 2_000_000):
    answer = [0,0,2 * cap]
    minimum = int((cap * 4) ** 0.25) 
    maximum = int((cap * 2) ** 0.5)
    for m in range(2, maximum):
        guess = ((cap * 4) / (m * (m+1))) ** 0.5
        under_guess = floor(guess) 
        over_guess = ceil(guess)
        for n in range(under_guess,over_guess):
            rectangles = count_rectangles(m,n)
            if abs(cap - rectangles) < abs(cap - answer[2]):
                answer = [m,n,rectangles]
            
    return answer[0] * answer[1]

if __name__ == "__main__":
    test(main,10)