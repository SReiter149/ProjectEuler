"""
PROBLEM: 
Working from left-to-right if no digit is exceeded by the digit to its left it is called an increasing number
Similarly if no digit is exceeded by the digit to its right it is called a decreasing number
We shall call a positive integer that is neither increasing nor decreasing a "bouncy" number
How many numbers below a googol (10^100) are not bouncy?

ANSWER: 51161058134250
COMPLEXITY:
"""
from useful_functions import test
from scipy.special import comb
from math import comb as combination

def find_decreasing(digits):
    answer = 0
    ways = [[1 for i in range(0,10)]]
    for i in range(digits):
        new_row = [sum(ways[-1][:j + 1]) for j in range(len(ways[-1]))]
        answer += sum(new_row)
        ways.append(new_row)
    return answer - 1

def find_increasing(digits):
    answer = 0
    ways = [[1 for i in range(0,10)]]
    for i in range(digits):
        new_row = [sum(ways[-1][:j + 1]) for j in range(len(ways[-1]))]
        answer += sum(new_row)
        answer -= new_row[0]
        ways.append(new_row)
    print(ways)
    return answer - 1

def brute_force(digits = 5):
    return find_decreasing(digits) + find_increasing(digits) - 9

def eligant_solution(digits = 100):
    answer = 0
    for n in range(1, digits + 1):
        decreasing = combination(9 + n, 9)
        increasing = combination(8 + n, 8)
        answer += decreasing +  increasing - 10 # 00...00, 11...11, ... , 99...99
    return answer


if __name__ == "__main__":
    # test(brute_force,1)
    # print()
    print(int(comb(109, 9) + comb(110, 10) - 10 * comb(100, 1) - 1)) # exact formula though not sure how to get it
    test(eligant_solution,1, 100)

"""
NOTES: 
think stars and bars where stars are the number of digits and bars are the times your increment or decrement
"""