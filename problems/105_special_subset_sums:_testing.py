"""
PROBLEM:
In the text file, identify all the special sum sets, A1, A2, ..., Ak, and find the value of S(A1) + S(A2) + ... + S(Ak).
ANSWER: 73702
COMPLEXITY:
"""
from useful_functions import test
from itertools import chain,combinations
from math import ceil

def check_sums(check):
    sums = []
    for x in chain.from_iterable(combinations(check, r) for r in range(len(check)+1)):
        temp = sum(x)
        if temp in sums:
            return False
        sums.append(temp)  
    return True

def check(check):
    for i in range(1, ceil(len(check)/2)):
        if sum(check[:i + 1]) <= sum(check[-i:]):
            return False
    return check_sums(check)

def brute_force(file = "files/p105_sets.txt"):
    sets = open(file).read().split("\n")
    sets = [sorted([int(i) for i in str_set.split(",")]) for str_set in sets]
    print(sets)
    answer = 0
    for test in sets:
        if check(test):
            answer += sum(test)
    print(answer)
    pass

def eligant_solution():
    pass

if __name__ == "__main__":
    test(brute_force,1)
    print()
    test(eligant_solution,1)

"""
NOTES:
"""