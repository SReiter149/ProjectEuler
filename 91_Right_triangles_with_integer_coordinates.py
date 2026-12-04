"""
PROBLEM
The points P (x1, y1) and Q (x2, y2) are plotted at integer co-ordinates and are joined to the origin, O(0,0), to form ΔOPQ. Given that 0 ≤ x1, y1, x2, y2 ≤ 50, how many right triangles can be formed by OPQ?
"""

"""
ANSWER: 14234
COMPLEXITY: O(n^4)
"""

import time
from useful_functions import test
import numpy as np
# import numpy as np
# np.set_printoptions(threshold= sys.maxsize)
# np.set_printoptions(linewidth=np.inf)
# import math
# from itertools import permutations, enumerate

def is_right(P, Q):
    dots = [np.dot(P,Q), np.dot(P, P-Q), np.dot(Q, P-Q)]
    return (0 in dots)

def brute_force(cap = 50):
    answer = 0
    for i in range(1, (cap + 1) ** 2):
        x1 = i % (cap + 1)
        y1 = i // (cap + 1)
        for j in range(1, i):
            x2 = j % (cap + 1)
            y2 = j // (cap + 1)

            if is_right(np.array([x1, y1]), np.array([x2, y2])):
                answer += 1
    return answer

def eligant_solution(cap = 50):
    answer = 0
    for i in range(1, (cap + 1) ** 2):
        x1 = i % (cap + 1)
        y1 = i // (cap + 1)
        answer += 1
        for y2 in range(y1):
            temp = ((x1**2 + y1 ** 2) ** 0.5)/2 - (y2 - y1/2) **2
            if temp == 0:
                if x1/2 % 1 == 0:
                    answer += 1
            if temp > 0:
                temp = temp ** 0.5
                if (x1/2 + temp) % 1 == 0:
                    answer += 1
                if (x1/2 - temp) % 1 == 0:
                    answer += 1
    return answer

if __name__ == "__main__":
    # test(brute_force,1,)
    # print()
    test(eligant_solution,1,)

"""
NOTES: 
eligant solution would be to solve the diophantine equation for the circle
x^2 - x1x + y^2 + y1y = 0
https://www.desmos.com/calculator/qz81bsb6hb 


"""