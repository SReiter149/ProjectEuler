"""
PROBLEM: condsider the infinite polynomial series A(x) = xG1 + x^2G2 + x^3G3 + ... where Gk is the kth term of the recurrance where Gk = G(k-1) + G(k-2) where G1 = 1, G2 = 4

we care about when A(x) is a positive integer
We shall call A(x) a golden nugget if x is rational. Find the sum of the first thirty golden nuggets
nugget 1: 2
nugget 2: 5
nugget 20: 211345365 
ANSWER:
COMPLEXITY:
"""
from useful_functions import test

def G(k):
    g1 = 1
    g2 = 4
    for i in range(k-1):
        g1, g2 = g2, g1+g2
    return g2

def exploration():
    y = 2
    sum = 0
    count = 0
    while True:
        
        if (5*y*y + 14*y + 1) ** 0.5 % 1 == 0:
            temp = (5*y*y + 14*y + 1) ** 0.5
            x = (temp - y - 1 ) / (2 * y + 6)
            A = round((- 3 * x * x - x) / ( x * x + x - 1))
            count += 1
            sum += A
            print(count, y, x, A, sum)
            
        y += 1

def brute_force():
    pass

def solve_equation(count, x, y):
    solutions = []
    while len(solutions) != count:
        if x > 0:
            solutions.append(x)
        x,y = -9*x - 4*y - 14, -20*x-9*y-28
    return solutions


def eligant_solution(count = 30):
    solutions = solve_equation(count//2, 2, -7) + solve_equation(count//2, 0,-1) + solve_equation(count//2,0,1) + solve_equation(count//2, -4, 5) + solve_equation(count//2, -3, 2) + solve_equation(count//2, -3, -2)

    solutions = sorted(list(set(solutions)))
    final_solutions = solutions[0:count]
    print(final_solutions)
    return sum(final_solutions)

if __name__ == "__main__":
    # for i in range(20):
    #     print(G(i))
    # exploration()
    # test(brute_force,1)
    # print()
    test(eligant_solution,1)

"""
NOTES:
obsidian://advanced-uri?vault=Vault%20&filepath=Atomic%2520Notes%252F140_project_euler.md 
""" 