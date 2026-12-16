"""
PROBLEM: 
A bag contains one red disc and one blue disc. In a game of chance a player takes a disc at random and its colour is noted. After each turn the disc is returned to the bag, an extra red disc is added, and another disc is taken at random.

The player pays £1 to play and wins if they have taken more blue discs than red discs at the end of the game.

If the game is played for four turns, the probability of a player winning is exactly 11/120, and so the maximum prize fund the banker should allocate for winning in this game would be £10 before they would expect to incur a loss. Note that any payout will be a whole number of pounds and also includes the original £1 paid to play the game, so in the example given the player actually wins £9.

Find the maximum prize fund that should be allocated to a single game in which fifteen turns are played.
ANSWER: 2269
COMPLEXITY:
"""
from useful_functions import test
from itertools import combinations
from math import factorial, prod

def brute_force(turns = 15):
    total_ways = factorial(turns + 1)
    favorable_ways = 1
    for red_picks in range(1,int(turns/2 + 0.5)):
        for comb in combinations(range(1,turns + 1), red_picks):
            favorable_ways += prod(comb)
    print(favorable_ways, total_ways)
    return int(total_ways/favorable_ways)

def eligant_solution(turns = 15):
    pass

if __name__ == "__main__":
    for i in range(30):
        print(brute_force(i))
    test(brute_force,1, 400)
    # print()
    # test(eligant_solution,1)

"""
NOTES:
"""