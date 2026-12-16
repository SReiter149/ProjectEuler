"""
PROBLEM
Using a combination of grey square tiles and oblong tiles chosen from: red tiles (measuring two units), green tiles (measuring three units), and blue tiles (measuring four units), it is possible to tile a row measuring five units in length in exactly fifteen different ways.

How many ways can a row measuring fifty units in length be tiled?
ANSWER: 100808458960497
COMPLEXITY:
"""
from useful_functions import test

def brute_force(length = 50):
    condition = [0,1,0,0,0,0]#ends block,#1 black, 2 black, 3 black, 4 black, 5 or more black
    for i in range(length - 1):
        condition = [condition[2] + 2 * condition[3] + 3 * condition[4] + 3 * condition[5], condition[0], condition[1], condition[2], condition[3], condition[4]]
        print(sum(condition), condition)
    return sum(condition)

def F(m,n):
    condition = [1] + [0] * (m-1) + [1]
    for i in range(n - m):
        condition = [condition[0] + condition[-1]] + condition[0:m-1] + [condition[-2] + condition[-1]]   
    return sum(condition)


def eligant_solution(length = 50):
    terms = [0,0,0,1]
    for i in range(length):
        terms.append(sum(terms[-4:]))
    print(terms)
    return terms[-1]
    pass

if __name__ == "__main__":
    # test(brute_force,1, 7)
    # print()
    test(eligant_solution,1, 50)

"""
NOTES:
"""