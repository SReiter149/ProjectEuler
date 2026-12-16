"""
PROBLEM:
For n = 12, how many of the 261625 subset pairs that can be obtained need to be tested for equality?
ANSWER:
COMPLEXITY:
"""
from useful_functions import test
from math import comb

def possible_pairs(n):
    possible = 0
    for first_choice in range(1, n//2 + 1):
        for second_choice in range(first_choice, n - first_choice + 1):
            num_combo = comb(n, first_choice) * comb(n-first_choice, second_choice)
            if first_choice == second_choice:
                num_combo //= 2
            possible += num_combo
    return possible



def brute_force(n = 12):
    answer = 0
    for picks in range(4, n + 1, 2):
        combinations = 0
        subtract = 0
        while subtract * 2 != picks:
            print(picks - subtract * 2 - 2, picks // 2 - subtract)
            combinations += comb(picks - subtract * 2 - 2, picks // 2 - subtract)
            subtract += 1
        answer += (comb(n, picks) * combinations)
    return answer

def eligant_solution():
    pass

if __name__ == "__main__":
    # test(possible_pairs,1, 12)
    test(brute_force, 1)
    # print()
    # test(eligant_solution,1)

"""
NOTES:
mostly a pencil and paper solution: 
obsidian://open?vault=Vault%20&file=106_project_euler
"""