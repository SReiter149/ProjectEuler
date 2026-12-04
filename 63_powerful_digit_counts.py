"""
PROBLEM
"""
import time
from useful_functions import test
# import numpy as np
import math
# from itertools import permutations


def main():
    answer = 0
    for i in range(1,10):
        j = 1
        while True:
            if int(math.log10(i ** j)+1) != j:
                break
            answer += 1
            j += 1
    return answer

test(main,10)