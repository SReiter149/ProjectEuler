"""
PROBLEM: Find the unique positive integer whose square has the form 1_2_3_4_5_6_7_8_9_0, where each “_” is a single digit.
ANSWER: 1389019170
COMPLEXITY: O(n^2)
"""
from useful_functions import test

def fits(n):
    digits = [int(i) for i in str(n)]
    if len(digits) != 19:
        return False
    for i in range(10):
        if digits[2*i] != (i+1) % 10:
            return False
    return True


def main():
    n = 1389027000     #sqrt(the maximum solution)
    while True:
        if fits((n+30)**2):
            return n+30
        if fits((n+70)**2):
            return n+70
        n -= 100

if __name__ == "__main__":
    test(main,1)