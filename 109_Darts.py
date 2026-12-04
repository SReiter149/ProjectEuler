"""
PROBLEM: How many distinct ways can a player checkout with a score less than 100?
ANSWER:
COMPLEXITY:
"""
from useful_functions import test
from itertools import combinations

def brute_force(cap = 100):
    doubles = [2 * i for i in range(1, 21)]
    doubles.append(50)
    singles = [i for i in range(1,21)]
    singles.extend([3 * i for i in range(1,21)])
    singles.append(25)
    singles.extend(doubles)
    print(doubles)
    print(singles)
    ways = [0] * cap
    for double in doubles:
        if double < cap:
            ways[double] += 1
        for single in singles:
            temp = double + single
            if temp < cap:
                ways[temp] += 1
            temp = double + 2 * single
            if temp < cap:
                ways[temp] += 1
        for combination in combinations(singles, 2):
            temp = sum(combination) + double
            if temp < cap:
                ways[temp] += 1
    print(ways[6])
    return sum(ways)
    pass

def eligant_solution():
    pass

if __name__ == "__main__":
    test(brute_force,1,)
    # print()
    # test(eligant_solution,1)

"""
NOTES:
"""