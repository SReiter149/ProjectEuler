"""
PROBLEM:
We shall define C(n) to represent the number of cuboids that contain n cubes in one of its layers. So C(22) = 2, C(46) = 4, C(78) = 5, and C(118) = 8.
Find the least value of n for which C(n) = 1000.
22, 46,78, 118
ANSWER: 18522
COMPLEXITY:
"""
from useful_functions import test

def brute_force(cap = 1000):
    small_cap = cap * 100
    big_cap = cap * 200
    c = [0] * (big_cap)
    for A in range(1, small_cap + 1):
        for B in range(A,small_cap//A + 1):
            for C in range(B, 2*small_cap //A //B):
                n = 2*(A*B + A*C + B*C)
                add = A+B+C
                i = 1
                while n < small_cap:                    
                    c[n] += 1
                    n += 4 * add
                    if i >= 2:
                        n += 8 * (i-1)
                    i += 1
    print("test_done")
    for i in range(big_cap):
        if c[i] == cap:
            return i



    pass

def eligant_solution():
    pass

if __name__ == "__main__":
    test(brute_force,1)
    test(brute_force,1, 10)
    # print()
    # test(eligant_solution,1)

"""
NOTES:
"""