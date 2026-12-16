"""
PROBLEM
By using each of the digits from the set, {1, 2, 3, 4}, exactly once, and making use of the four arithmetic operations (+, −, *, /) and brackets/parentheses, it is possible to form different positive integer targets. Find the set of four distinct digits, a < b < c < d, for which the longest set of consecutive positive integers, 1 to n, can be obtained, giving your answer as a string: abcd.
ANSWER:
COMPLEXITY:
"""
from useful_functions import test
from itertools import permutations, combinations
import time as time


def all_nums(x,y):
    yield x+y
    yield x-y
    yield y-x
    yield x*y
    if x != 0:
        yield y/x
    if y != 0:
        yield x/y

def brute_force(cap = 10):
    answers = []
    for a in range(1,cap):
        for b in range(a+1, cap):
            for c in range(b + 1, cap):
                for d in range(c + 1, cap):
                    numbers = [True] + [False] * (9 * 8 * 7 * 6)
                    all_numbers = [a,b,c,d]
                    for nums in permutations(all_numbers, 4):
                        for num1 in all_nums(nums[0], nums[1]):
                            for num2 in all_nums(num1, nums[2]):
                                for num3 in all_nums(num2, nums[3]):
                                    if num3 % 1 == 0 and num3 > 0:
                                        numbers[int(num3)] = True
                    answers.append([numbers.index(False), f"{a}{b}{c}{d}"])
    return max(answers)


def find_2(a,b):
    possibles = set([a+b, a-b, b-a, a*b])
    if b!=0:
        possibles.add(a/b)
    if a!=0:
        possibles.add(b/a)
    return possibles

def find_3(a,b,c):
    possibles = set()
    for n in find_2(a,b):
        possibles = possibles.union(find_2(c,n))
    for n in find_2(a,c):
        possibles = possibles.union(find_2(b,n))
    for n in find_2(b,c):
        possibles = possibles.union(find_2(a,n))
    return possibles

def find_4(a,b,c,d):
    possibles = set()
    for n in find_3(a,b,c):
        possibles = possibles.union(find_2(d,n))
    for n in find_3(a,b,d):
        possibles = possibles.union(find_2(c,n))
    for n in find_3(a,c,d):
        possibles = possibles.union(find_2(b,n))
    for n in find_3(b,c,d):
        possibles = possibles.union(find_2(a,n))
    return possibles

def brute_force2(cap = 10):
    answers = []
    test_set = set([i for i in range(1,100)])
    for a in range(1,cap):
        for b in range(a+1, cap):
            for c in range(b + 1, cap):
                for d in range(c + 1, cap):
                    possibles = find_4(a,b,c,d)
                    answers.append([min(test_set - possibles), f"{a}{b}{c}{d}"])
    return max(answers)


def eligant_solution():
    pass

if __name__ == "__main__":
    test(brute_force, 1)
    test(brute_force2,1)


"""
NOTES:
"""