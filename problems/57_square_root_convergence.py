"""
It is possible to show that the square root of two can be expressed as an infinite continued fraction.
√2 =1+1/ {2+1/{2 +1/{2+...}}}
<p>By expanding this for the first four iterations, we get:
<p>$1 + \frac 1 2 = \frac  32 = 1.5
$1 + \frac 1 {2 + \frac 1 2} = \frac 7 5 = 1.4
$1 + \frac 1 {2 + \frac 1 {2+\frac 1 2}} = \frac {17}{12} = 1.41666 
$1 + \frac 1 {2 + \frac 1 {2+\frac 1 {2+\frac 1 2}}} = \frac {41}{29} = 1.41379 \dots
The next three expansions are $\frac {99}{70}$, $\frac {239}{169}$, and $\frac {577}{408}$, but the eighth expansion, $\frac {1393}{985}$, is the first example where the number of digits in the numerator exceeds the number of digits in the denominator
In the first one-thousand expansions, how many fractions contain a numerator with more digits than the denominator
"""
import time
from useful_functions import test
import matplotlib.pyplot as plt
# import numpy as np
import math
# from itertools import permutations

def main(cap = 1000):
    numerators = [3]
    denominators = [2]
    answer = 0
    for i in range(cap):
        denominators.append(numerators[-1] + denominators[-1])
        numerators.append(denominators[-1] + denominators[-2])
        if int(math.log10(numerators[-1])) > int(math.log10(denominators[-1])):
            answer += 1
    # fractions = [numerators[i]/denominators[i] for i in range(len(numerators))]
    # plt.plot(list(range(len(numerators))), fractions)
    # plt.show()
    return answer

test(main,10)