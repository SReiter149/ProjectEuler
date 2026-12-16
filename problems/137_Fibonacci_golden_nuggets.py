"""
PROBLEM: 
Consider the infinite polynomial series A_F(x) = x F_1 + x^2 F_2 + x^3 F_3 + ..., where F_k is the kth term in the Fibonacci sequence: $1, 1, 2, 3, 5, 8, \dots$; that is, $F_k = F_{k-1} + F_{k-2}, F_1 = 1 and F_2 = 1.
For this problem we shall be interested in values of $x$ for which $A_F(x)$ is a positive integer
We shall call $A_F(x)$ a golden nugget if $x$ is rational, because they become increasingly rarer; for example, the 10th golden nugget is 74049690.
Find the 15th golden nugget.
ANSWER: 1120149658760
COMPLEXITY:
"""
from useful_functions import test

def exploration():
    y = 2
    last_y = 0
    while True:
        if (5*y*y + 2*y + 1) ** 0.5 % 1 == 0:
            print(y, y - last_y)
            last_y = y
        y += 1
def brute_force():
    # for i in range(20):
    #     print(g(i))
    pass

def eligant_solution():
    pass

if __name__ == "__main__":
    exploration()
    test(brute_force,1)
    print()
    test(eligant_solution,1)

"""
NOTES:
"""