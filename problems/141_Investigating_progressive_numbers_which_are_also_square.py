"""
PROBLEM
ANSWER: 878454337159
COMPLEXITY:
"""
from useful_functions import test

def brute_force(cap = 10 ** 12):
    progressive_squares = set()
    for a in range(1, int(cap ** 0.5)):
        i_cap = int(cap / a ** 2) + 1
        for i in range(1, i_cap):
            if a * i + a * i * i > cap:
                break
            j_cap = int((cap / a ** 2 / i) ** (1/3)) + 1
            for j in range(i + 1, j_cap):
                value = a ** 2 * i * j ** 3 + a * i ** 2
                if value > cap:
                    break
                if int(value ** 0.5) ** 2 == value:
                    print(a, i ,j)
                    print(f"{a*i*j} * {a * j * j} + {a * i * i} ={value}")
                    print()
                    progressive_squares.add(value)
    return sum(progressive_squares)

def eligant_solution(cap = 10** 12):
    progressive_squares = set()
    for j in range(2, int(cap ** (1/3)) + 1):
        for i in range(1, j):
            if i * j * j * j + i * i > cap: 
                break
            for a in range(1, int(cap / (j ** 3 * i))):
                value = a*a * i * j*j*j + a * i*i
                if value > cap:
                    break
                root = int(value ** 0.5)
                if root * root == value:
                    print(a, i ,j)
                    print(f"{a*i*j} * {a * j * j} + {a * i * i} ={value}")
                    print()
                    progressive_squares.add(value)
    return sum(progressive_squares)
if __name__ == "__main__":
    # test(brute_force,1, 1_000_000_000_000)
    print()
    test(eligant_solution,1, 1_000_000_000_000)

"""
NOTES:
"""