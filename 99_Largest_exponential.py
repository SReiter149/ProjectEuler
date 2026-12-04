"""
Comparing two numbers written in index form like 2^11 and 3^7 is not difficult, as any calculator would confirm that 2^11 = 2048 < 3^7 = 2187.

However, confirming that 632382^518061 > 519432^525806 would be much more difficult, as both numbers contain over three million digits.

Using base_exp.txt (right click and 'Save Link/Target As...'), a 22K text file containing one thousand lines with a base/exponent pair on each line, determine which line number has the greatest numerical value.

NOTE: The first two lines in the file represent the numbers in the example given above.
ANSWER:
COMPLEXITY: 
"""
import time
from useful_functions import test
import numpy as np
from math import log10
# np.set_printoptions(threshold= sys.maxsize)
# np.set_printoptions(linewidth=np.inf)
# import math
# from itertools import permutations


def main(file = "files/p099_base_exp.txt"):
    f = open(file).read()
    f = f.split("\n")
    terms = np.array([i.split(",") for i in f]).astype(float)
    answer = [0,0] #max, term
    for i in range(len(terms)):
        temp = log10(terms[i,0]) * terms[i,1]
        if temp > answer[0]:
            print(terms[i], temp)
            answer[0] = temp
            answer[1] = i
    return answer[1] + 1

if __name__ == "__main__":
    test(main,1)