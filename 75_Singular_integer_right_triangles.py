"""
PROBLEM
It turns out that 12 cm is the smallest length of wire that can be bent to form an integer sided right angle triangle in exactly one way, but there are many more examples.

12 cm: (3,4,5)
24 cm: (6,8,10)
30 cm: (5,12,13)
36 cm: (9,12,15)
40 cm: (8,15,17)
48 cm: (12,16,20)

In contrast, some lengths of wire, like 20 cm, cannot be bent to form an integer sided right angle triangle, and other lengths allow more than one solution to be found; for example, using 120 cm it is possible to form exactly three different integer sided right angle triangles.

120 cm: (30,40,50), (20,48,52), (24,45,51)

Given that L is the length of the wire, for how many values of L ≤ 1,500,000 can exactly one integer sided right angle triangle be formed?
ANSWER: 161667
COMPLEXITY
"""
import time
from useful_functions import test
import math
# import numpy as np
# np.set_printoptions(threshold= sys.maxsize)
# np.set_printoptions(linewidth=np.inf)
# import math
# from itertools import permutations, enumerate

def euclids_formula(m,n):
    a = 2 * m*n
    b = (m**2 - n**2)
    c = (m**2 + n**2) 
    return int(a),int(b),int(c)


def main(cap = 1500000):
    possibles = [0 for i in range(cap + 1)]
    m_max = int((cap/2) ** 0.5)
    for m in range(2, m_max):
        for n in range(m-1, -1, -2):
            if math.gcd(m,n) == 1:
                perimeter = 2*(m**2 + m*n)
                temp = perimeter
                while temp <= cap:
                    possibles[temp] += 1
                    temp += perimeter
    return possibles.count(1),# [i for i, x in enumerate(possibles) if x == 1], [i for i, x in enumerate(possibles) if x == 2], [i for i, x in enumerate(possibles) if x == 3], [i for i, x in enumerate(possibles) if x == 4]
if __name__ == "__main__":
    test(main,1)