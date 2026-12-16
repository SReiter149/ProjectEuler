"""
PROBLEM:
Find the least value of M such that the number of solutions first exceeds one million.
ANSWER: 1818
COMPLEXITY:
"""
from useful_functions import test
import math

def shortest_routes(sides):
    return ((sides[0] + sides[1]) ** 2 + sides[2] ** 2) ** 0.5

def brute_force(cap = 1_000_000):
    answer = 0
    a = 1
    while answer < cap:
        for b in range(a, cap + 1):
            for c in range(b, cap + 1):
                if shortest_routes([a,b,c]) % 1 == 0:
                    answer += 1
        a += 1
    return answer

def combinations(a, bc):
    if 2*a < bc:
        return 0
    elif a >= bc:
        return (bc//2)
    if bc % 2 == 0:
        return a + 1 - ((bc)//2)
    return a - ((bc-1)//2)
    
def eligant_solution(cap = 1_000_000):
    limit = int(cap ** 0.75)
    triples = [0]*(limit + 1)
    for m in range(1,int((2*limit)**0.5)+1):
        for n in range(1,m):
            if (m+n) % 2 == 1 and math.gcd(m,n) == 1:
                b = m**2 - n**2
                c = 2*m*n
                for k in range(1, int(limit/b) + 1):
                    triples[k*b] += combinations(k*b, k*c)
                for k in range(1, int(limit/c) + 1):
                    triples[k*c] += combinations(k*c, k*b)

    answer = 0
    for x in range(len(triples)):
        answer += triples[x]
        if answer > cap:
            return x
if __name__ == "__main__":
    # test(brute_force,1, 64210)
    test(eligant_solution,1)

"""
NOTES:
"""