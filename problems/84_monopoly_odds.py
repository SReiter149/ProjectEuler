"""
PROBLEM
A player starts on the GO square and adds the scores on two 6-sided dice to determine the number of squares they advance in a clockwise direction. Without any further rules we would expect to visit each square with equal probability: 2.5%. However, landing on G2J (Go To Jail), CC (community chest), and CH (chance) changes this distribution.

In addition to G2J, and one card from each of CC and CH, that orders the player to go directly to jail, if a player rolls three consecutive doubles, they do not advance the result of their 3rd roll. Instead they proceed directly to jail.

At the beginning of the game, the CC and CH cards are shuffled. When a player lands on CC or CH they take a card from the top of the respective pile and, after following the instructions, it is returned to the bottom of the pile. There are sixteen cards in each pile, but for the purpose of this problem we are only concerned with cards that order a movement; any instruction not concerned with movement will be ignored and the player will remain on the CC/CH square.

Community Chest (2/16 cards):
Advance to GO
Go to JAIL

Chance (10/16 cards):
Advance to GO
Go to JAIL
Go to C1
Go to E3
Go to H2
Go to R1
Go to next R (railway company)
Go to next R
Go to next U (utility company)
Go back 3 squares.
The heart of this problem concerns the likelihood of visiting a particular square. That is, the probability of finishing at that square after a roll. For this reason it should be clear that, with the exception of G2J for which the probability of finishing on it is zero, the CH squares will have the lowest probabilities, as 5/8 request a movement to another square, and it is the final square that the player finishes at on each roll that we are interested in. We shall make no distinction between "Just Visiting" and being sent to JAIL, and we shall also ignore the rule about requiring a double to "get out of jail", assuming that they pay to get out on their next turn.

By starting at GO and numbering the squares sequentially from 00 to 39 we can concatenate these two-digit numbers to produce strings that correspond with sets of squares.

Statistically it can be shown that the three most popular squares, in order, are JAIL (6.24%) = Square 10, E3 (3.18%) = Square 24, and GO (3.09%) = Square 00. So these three most popular squares can be listed with the six-digit modal string: 102400.

If, instead of using two 6-sided dice, two 4-sided dice are used, find the six-digit modal string.
ANSWER:
COMPLEXITY:
"""
from useful_functions import test
from numpy.random import shuffle, randint


class monopoly:
    def __init__(self, dice = 4):
        self.location = 0
        self.num_doubles = 0
        self.ending_spots = {i:0 for i in range(40)}
        self.CH = [i for i in range(1,17)]
        shuffle(self.CH)

        self.CC = [i for i in range(1,17)]
        shuffle(self.CC)
        self.dice = dice

    def community_chest(self):
        card = self.CC.pop(0)
        self.CC.append(card)
        if card == 1:
            self.location = 0
        elif card == 2:
            self.location = 10
        
    def chance(self):
        card = self.CH.pop(0)
        self.CH.append(card)
        if card == 1:
            self.location = 0
        elif card == 2:
            self.location = 1
        elif card == 3:
            self.location = 11
        elif card == 4:
            self.location = 24
        elif card == 5:
            self.location = 39
        elif card == 6:
            self.location = 5
        elif card == (7 or 8):
            if self.location == 7:
                self.location = 15
            elif self.location == 22:
                self.location = 25
            elif self.location == 36:
                self.location = 5
        elif card == 9:
            if self.location == (7 or 36):
                self.location = 12
            elif self.location == 22:
                self.location = 28
        elif card == 10:
            self.location -= 3

    def move(self, roll1, roll2):
        # check doubles
        if roll1 == roll2: 
            self.num_doubles += 1
            if self.num_doubles == 3:
                self.location = 10
                return
        else:
            self.num_doubles = 0

        # move player
        self.location += roll1
        self.location += roll2
          
        # check change/community chance
        if self.location == (2 or 17 or 33):
            self.community_chest()
        elif self.location == (7 or 22 or 36):
            self.chance()
         
        self.location = self.location % 40
    def play(self):
        move_num = 0
        while True:
            dice1 = randint(1, self.dice + 1)
            dice2 = randint(1, self.dice + 1)
            self.move(dice1, dice2)
            move_num += 1
            self.ending_spots[self.location] += 1
            if move_num % 100000 == 0:
                
                temp = sorted(self.ending_spots.items(), key=lambda x:x[1])
                temp.reverse()
                print([[x[0], round(100 * x[1]/move_num, 3)] for x in temp])
                print()

def brute_force():
    game = monopoly()
    game.play()

def eligant_solution():
    pass

if __name__ == "__main__":
    test(brute_force,1)
    print()
    test(eligant_solution,1)

"""
NOTES:
Monte Carlo
"""