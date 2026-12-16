"""
PROBLEM
Consider the isosceles triangle with base length, b = 16, and legs, L = 17

By using the Pythagorean theorem it can be seen that the height of the triangle, h = V(17^2 - 8^2) = 15, which is one less than the base length
With b = 272 and L = 305, we get h = 273, which is one more than the base length, and this is the second smallest isosceles triangle with the property that h = b ± 1
Find sum L for the twelve smallest isosceles triangles for which h = b±1 and b, L are positive integers.

ANSWER:
COMPLEXITY:
"""
from useful_functions import test
from decimal import *

getcontext().prec = 20
def brute_force():
    answer = 0
    answer_count = 0
    B = Decimal(16)
    while True:
        # print(B)
        #H = B - 1
        H = B - 1
        L = ((H ** 2) + (B/2)**2).sqrt()
        if L % 1 == 0:
            answer += L
            answer_count += 1
            print(B,H,L)
        #H = B + 1
        H = B + 1
        L = ((H ** 2) + (B/2)**2).sqrt()
        if L % 1 == 0:
            answer += L
            answer_count += 1
            print(B,H,L)
        if answer_count == 12:
            break
        B += 16
    return  int(answer)

def eligant_solution(n = 12):
    x1 = 1
    x2 = 17
    solutions = [17]
    for i in range(n-1):
        x1,x2 = x2, 18*x2 - x1
        solutions.append(x2)
    print(solutions)
    return sum(solutions)


if __name__ == "__main__":
    # test(brute_force,1)
    print()
    test(eligant_solution,1)

"""
NOTES:
"""