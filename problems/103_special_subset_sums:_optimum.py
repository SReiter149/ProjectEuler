"""
PROBLEM:
Let S(A) represent the sum of elements in set A of size n. We shall call it a special sum set if for any two non-empty disjoint subsets, B and C, the following properties are true:

S(B) ≠ S(C); that is, sums of subsets cannot be equal.
If B contains more elements than C then S(B) > S(C).

Given that A is an optimum special sum set for n = 7, find its set string.
1:0
2:1
3:1
4:2
5:2
ANSWER:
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
            print("reason 2")
            print(x, temp)
            return False
        sums.append(temp)  
    return sums

def find_min_a(additions):
    return max(sum(additions[-1:]) - sum(additions[:2]), sum(additions[-2:]) - sum(additions[:3]), sum(additions[-3:]) - sum(additions[:4])) + 1

def check(check):
    for i in range(1, ceil(len(check)/2)):
        if sum(check[:i + 1]) <= sum(check[-i:]):
            print("reason 1")
            print(check[:i + 1], check[-i:])
            return False
    return check_sums(check)

def false_rule(original):
    b = original[len(original)//2]
    new = [b]
    for value in original:
        new.append(b+ value)
    return new

def guess_and_check(guess = [11,7,1,1,2,3]):
    differences = guess #[11,7,1,1,2,3]
    additions = []
    for i in range(0,len(differences)+1):
        additions.append(sum(differences[:i]))
    a = find_min_a(additions)
    check_set = []
    for addition in additions:
        check_set.append(a + addition)
    print(additions, check_set, a)  
    return check(check_set)

def eligant_solution():
    pass

if __name__ == "__main__":
    test(guess_and_check, 1)
    # test(brute_force,1)
    # print()
    # test(eligant_solution,1)

"""
NOTES:
Very guess and check method with testing different differences. 
"""