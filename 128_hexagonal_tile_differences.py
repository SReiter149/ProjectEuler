"""
PROBLEM: 

A hexagonal tile with number 1 is surrounded by a ring of six hexagonal tiles, starting at "12 o'clock" and numbering the tiles 2 to 7 in an anti-clockwise direction. New rings are added in the same fashion, with the next rings being numbered 8 to 19, 20 to 37, 38 to 61, and so on. 
By finding the difference between tile n and each of its six neighbours we shall define PD(n) to be the number of those differences which are prime.
By finding the difference between tile n and each of its six neighbours we shall define PD(n) to be the number of those differences which are prime.
Find the 2000th tile in this sequence. 
ANSWER: 14516824220
COMPLEXITY:
"""
from useful_functions import test
def sieve_of_eratosthenes(cap:int):
    primes = [False, True] * ((cap + 1) // 2)
    if cap % 2 == 0:
        primes.append(False)
    primes[2] = True
    primes[1] = False
    for i in range(3,int(cap ** 0.5),2):
        if primes[i]:
            for j in range(2 * i, cap, i):
                primes[j] = False
    return primes

def brute_force(length = 2_000):
    answers = [1]
    is_prime = sieve_of_eratosthenes(1_000_000)

    hexagonal_corners = [[1,1,1,1,1,1], [2,3,4,5,6,7]]
    row_num = 2
    while len(answers) < length:
        least_num = hexagonal_corners[-1][0] + 6 * (row_num - 1)
        new_row = [least_num + n * row_num for n in range(0,6)]
        #check top number in last row
        if is_prime[(new_row[0] + (row_num) * 6 - 1) - (hexagonal_corners[-1][0])]: # upper right
            if is_prime[(new_row[0] + 1) - hexagonal_corners[-1][0] ]: # upper left
                if is_prime[(new_row[0]- 1) - hexagonal_corners[-1][0]]: #lower right
                    answers.append(hexagonal_corners[-1][0])
        
        #check last number in row
        if is_prime[(new_row[0] + (row_num) * 6 - 2) - (new_row[0] - 1)]: #upper right
            if is_prime[(new_row[0] - 1) - hexagonal_corners[-1][0]]: #upper left
                if is_prime[(new_row[0] - 1) - hexagonal_corners[-2][0]]: #lower left
                    answers.append(new_row[0] - 1)

        hexagonal_corners.append(new_row)
        row_num += 1
    return answers[length - 1],# answers

def eligant_solution():
    pass

if __name__ == "__main__":
    # print(sieve_of_eratosthenes(100))
    test(brute_force,1, 2_000)
    # print()
    # test(eligant_solution,1)

"""
NOTES: only first and last number in each row could even work. just check surrounding numbers and if they are prime. 
"""