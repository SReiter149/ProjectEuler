"""
For a number written in Roman numerals to be considered valid there are basic rules which must be followed. Even though the rules allow some numbers to be expressed in more than one way there is always a "best" way of writing a particular number.

For example, it would appear that there are at least six ways of writing the number sixteen:

IIIIIIIIIIIIIIII
VIIIIIIIIIII
VVIIIIII
XIIIIII
VVVI
XVI

However, according to the rules only XIIIIII and XVI are valid, and the last example is considered to be the most efficient, as it uses the least number of numerals.

The 11K text file, roman.txt (right click and 'Save Link/Target As...'), contains one thousand numbers written in valid, but not necessarily minimal, Roman numerals; see About... Roman Numerals for the definitive rules for this problem.

Find the number of characters saved by writing each of these in their minimal form.

Note: You can assume that all the Roman numerals in the file contain no more than four consecutive identical units.
answer 743
"""
import os
from useful_functions import test


def main(location = "files/p089_roman.txt"):
    shorten = 0
    f = open(location, "r")
    for line in f.readlines():
        if "IIII" in line:
            shorten += 2
            if "VIIII" in line:
                shorten += 1
        if "XXXX" in line:
            shorten += 2
            if "LXXXX" in line:
                shorten += 1
        if "CCCC" in line:
            shorten += 2
            if "DCCCC" in line:
                shorten += 1
    return shorten 

if __name__ == "__main__":
    test(main,1)