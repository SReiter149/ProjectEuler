"""
PROBLEM:
We can easily verify that none of the entries in the first seven rows of Pascal's triangle are divisible by 7:

 	 	 	 	 	 	 1
 	 	 	 	 	 1	 	 1
 	 	 	 	 1	 	 2	 	 1
 	 	 	 1	 	 3	 	 3	 	 1
 	 	 1	 	 4	 	 6	 	 4	 	 1
 	 1	 	 5	 	10	 	10	 	 5	 	 1
1	 	 6	 	15	 	20	 	15	 	 6	 	 1
However, if we check the first one hundred rows, we will find that only 2361 of the 5050 entries are not divisible by 7.

Find the number of entries which are not divisible by 7 in the first one billion (109) rows of Pascal's triangle.
ANSWER:
COMPLEXITY:
"""
from useful_functions import test

def brute_force(last_row = 10 ** 9):
    last_row = 100
    row_num = 0
    new_row = [1]
    answer = 1
    while row_num != (last_row - 1):
        new_row = [1] + [(new_row[i] + new_row[i+1]) % 7 for i in range(row_num)] + [1]
        row_num += 1
        answer += row_num - new_row.count(0) + 1
        print(row_num, new_row.count(0))
    print(answer)
    pass

def eligant_solution(MAX_row = 10**9):
    # assumes MAX_row > 6
    
    solution = 56 * ((MAX_row // 7) - 1) + 28
    for i in range(1, (MAX_row % 7) + 1):
        solution += i * 2

    # for i in range((MAX_row)//7 + 1):
    #     solution += 21 * i

    # solution += (MAX_row//7) * (6 + (6 - ((MAX_row % 7)-1))) * (MAX_row % 7) / 2
    # n = 6
    # print((6 - ((MAX_row % 7)-1)))
    # print(solution)
    # for i in range(MAX_row % 7):
    #     solution += n * (MAX_row)//7
    #     n -= 1
    # print(n)

    return solution


if __name__ == "__main__":
    # test(brute_force,1)
    # print()
    test(eligant_solution,1, 100)

"""
NOTES:
"""