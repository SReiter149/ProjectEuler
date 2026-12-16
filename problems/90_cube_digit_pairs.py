"""
PROBLEM
Each of the six faces on a cube has a different digit (0 to 9) written on it; the same is done to a second cube. By placing the two cubes side-by-side in different positions we can form a variety of 2-digit numbers.
However, for this problem we shall allow the 6 or 9 to be turned upside-down so that an arrangement like {0, 5, 6, 7, 8, 9} and {1, 2, 3, 4, 6, 7} allows for all nine square numbers to be displayed; otherwise it would be impossible to obtain 09
In determining a distinct arrangement we are interested in the digits on each cube, not the order.

{1, 2, 3, 4, 5, 6} is equivalent to {3, 6, 4, 1, 2, 5}
{1, 2, 3, 4, 5, 6} is distinct from {1, 2, 3, 4, 5, 9}

How many distinct arrangements of the two cubes allow for all of the square numbers to be displayed?
ANSWER: 1217
COMPLEXITY:
"""
from useful_functions import test
from itertools import combinations

def brute_force():
    digits = [0,1,2,3,4,5,6,7,8,6]
    count = 0
    for setA_digits in combinations(digits, 6):
        setA_bool = [True if i in setA_digits else False for i in range(9)]

        for setB_digits in combinations(digits,6):
            setB_bool = [True if i in setB_digits else False for i in range(10)]
            if (setA_bool[0] and setB_bool[1]) or (setB_bool[0] and setA_bool[1]):
                if (setA_bool[0] and setB_bool[4]) or (setB_bool[0] and setA_bool[4]):
                    if (setA_bool[0] and setB_bool[6]) or setB_bool[0] and (setA_bool[6]):
                        if (setA_bool[1] and setB_bool[6]) or (setB_bool[1] and setA_bool[6]):
                            if (setA_bool[2] and setB_bool[5]) or (setB_bool[2] and setA_bool[5]):
                                if (setA_bool[3] and setB_bool[6] or (setB_bool[3] and setA_bool[6])):
                                    if (setA_bool[4] and setB_bool[6] or (setB_bool[4] and setA_bool[6])): #checks for both 49 and 64 which is kind of nice
                                        if (setA_bool[8] and setB_bool[1]) or (setB_bool[8] and setA_bool[1]):
                                            count += 1
    return count//2

def eligant_solution(): #much slower though
    sq = {1,4,6,16,25,36,46,64,81}
    def check(xs,ys):
        pos = set((e for x in xs for y in ys for e in (10*x+y,10*y+x)))
        return sq <= pos
    dice = list(combinations((0,1,2,3,4,5,6,7,8,6),6))
    print(len([(a,b) for a in dice for b in dice if a < b and check(a,b)]))

if __name__ == "__main__":
    test(brute_force,1)
    print()
    test(eligant_solution,1)

"""
NOTES:
"""