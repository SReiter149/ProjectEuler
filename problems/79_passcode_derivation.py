"""
A common security method used for online banking is to ask the user for three random characters from a passcode. For example, if the passcode was 531278, they may ask for the 2nd, 3rd, and 5th characters; the expected reply would be: 317.

The text file, keylog.txt, contains fifty successful login attempts.

Given that the three characters are always asked for in order, analyse the file so as to determine the shortest possible secret passcode of unknown length.
ANSWER: 73162890
"""
import time
from useful_functions import test
import numpy as np
# import math
# from itertools import permutations


def main(file = "files/p079_keylog.txt"):
    f = open(file)
    passwords = f.read()
    passwords = passwords.split("\n")
    passwords = list(set(passwords))
    passwords.sort()

    password = []
    digits = np.array([list(i) for i in passwords]).astype(int)
    values = set(digits.reshape(-1))
    comes_after = {i:[] for i in values}


    print(comes_after)
    for x in digits:
        comes_after[x[0]].extend(x[1:])
        comes_after[x[1]].append(x[2])

    comes_after = {k:len(set(v)) for k,v in comes_after.items()}
    answer = "".join([str(i) for i in sorted(comes_after, key = comes_after.get, reverse = True)])
    return answer

if __name__ == "__main__":
    test(main,1)