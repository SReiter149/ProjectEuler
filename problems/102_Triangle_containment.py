"""
PROBLEM:
Three distinct points are plotted at random on a Cartesian plane, for which -1000 ≤ x, y ≤ 1000, such that a triangle is formed.

Consider the following two triangles:

A(-340,495), B(-153,-910), C(835,-947)

X(-175,41), Y(-421,-714), Z(574,-645)

It can be verified that triangle ABC contains the origin, whereas triangle XYZ does not.

Using triangles.txt (right click and 'Save Link/Target As...'), a 27K text file containing the co-ordinates of one thousand "random" triangles, find the number of triangles for which the interior contains the origin.

NOTE: The first two examples in the file represent the triangles in the example given above.
ANSWER: 228
COMPLEXITY
"""
import time
from useful_functions import test
# import numpy as np
# np.set_printoptions(threshold= sys.maxsize)
# np.set_printoptions(linewidth=np.inf)
# import math
# from itertools import permutations, enumerate

def x_int(p1, p2):
    if p1[1] == p2[1]:
        return None
    return -1 * p1[1] * (p1[0] - p2[0]) / (p1[1] - p2[1]) + p1[0]

def y_int(p1, p2):
    if p2[0] == p1[0]:
        return None
    return (p1[1] - p2[1])/(p2[0] - p1[0]) * p2[0] + p2[1]

def get_quadrant(point):
    if point[0] > 0:
        if point[1] > 0:
            return 1
        else:
            return 4
    if point[1] > 0:
        return 2
    return 3

def is_positive(n):
    return n > 0



def herons_formula(p1,p2,p3):
    L1 = ((p1[0] - p2[0]) **2 + (p1[1] - p2[1]) **2) ** 0.5
    L2 = ((p2[0] - p3[0]) **2 + (p2[1] - p3[1]) **2) ** 0.5
    L3 = ((p3[0] - p1[0]) **2 + (p3[1] - p1[1]) **2) ** 0.5

    s = 0.5 * (L1 + L2 + L3)
    
    return (s * (s-L1) * (s-L2) * (s - L3)) ** 0.5

def contains_origin(p1, p2, p3):
    total_area = herons_formula(p1,p2,p3)
    A1 = herons_formula(p1, p2, [0,0])
    A2 = herons_formula(p2, p3, [0,0])
    A3 = herons_formula(p1, p3, [0,0])

    
    return round(A1 + A2 + A3, 3) == round(total_area, 3)
    



def main(file = "files/p102_triangles.txt"):
    f = open(file).read()
    lines = f.split("\n")
    lines = lines[:-1]
    answer = 0
    for line in lines:
        nums = line.split(",")
        nums = [int(i) for i in nums]
        
        if contains_origin(nums[0:2],nums[2:4], nums[4:6]): answer +=1 
    return answer

if __name__ == "__main__":
    test(main, 1)