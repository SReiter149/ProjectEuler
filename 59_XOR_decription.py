"""
Each character on a computer is assigned a unique code and the preferred standard is ASCII (American Standard Code for Information Interchange). 
For example, uppercase A = 65, asterisk (*) = 42, and lowercase k = 107.

A modern encryption method is to take a text file, convert the bytes to ASCII, then XOR each byte with a given value, taken from a secret key. 
The advantage with the XOR function is that using the same encryption key on the cipher text, restores the plain text; 
for example, 65 XOR 42 = 107, then 107 XOR 42 = 65.

For unbreakable encryption, the key is the same length as the plain text message, and the key is made up of random bytes. 
The user would keep the encrypted message and the encryption key in different locations, and without both "halves", it is impossible to decrypt the message.

Unfortunately, this method is impractical for most users, so the modified method is to use a password as a key. 
If the password is shorter than the message, which is likely, the key is repeated cyclically throughout the message. 
The balance for this method is using a sufficiently long password key for security, but short enough to be memorable.

Your task has been made easy, as the encryption key consists of three lower case characters. 
Using p059_cipher.txt (right click and 'Save Link/Target As...'), a file containing the encrypted ASCII codes, 
and the knowledge that the plain text must contain common English words, decrypt the message and find the sum of the ASCII values in the original text.
ANSWER: 107359
"""

import time
from useful_functions import test
import numpy as np
# import math
# from itertools import permutations
    
def allowable(C):
    return (32 <= C and C <= 122)

def solution(file = "files/p059_cipher.txt"):  
    f = open(file)
    text = f.read()
    text = text.split(",")
    text = [int(i) for i in text]
    # print(text)

    text1 = np.array([text[i] for i in range(len(text)) if i%3 == 0])
    text2 = np.array([text[i] for i in range(len(text)) if i%3 == 1])
    text3 = np.array([text[i] for i in range(len(text)) if i%3 == 2])

    temp = [ord("e"), ord(" ")]
    possibles1 = [np.bincount(text1).argmax() ^ i for i in temp]
    possibles2 = [np.bincount(text2).argmax() ^ i for i in temp]
    possibles3 = [np.bincount(text3).argmax() ^ i for i in temp]
    print(possibles1, possibles2, possibles3)

    for i in possibles1:
        for j in possibles2:
            for k in possibles3:
                decoded = []
                t = [i,j,k]
                for count, letter in enumerate(text):
                    c = t[count % 3] ^ letter
                    decoded.append(c)
                    if not allowable(c):
                        break
                if len(decoded) == len(text):
                    print("".join([chr(a) for a in decoded]), "".join([chr(a) for a in t]))
                    return sum(decoded)
 
def attempt2(var = 0, file = "files/p059_cipher.txt"):
    if var == None:
        var = 0

    f = open(file)
    text = f.read()
    text = text.split(",")
    text = [int(i) for i in text]
    print(text)
    max_len = 0
    for i in range(26):
        for j in range(26):
            for k in range(26):
                decoded = []
                t = [i + 97, j + 97, k + 97]
                for p in range(len(text)):
                    c = t[p % 3] ^ text[p]
                    decoded.append(c)
                    if allowable(c) == False:
                        temp = [chr(i) for i in decoded]
                        if ["", "h", "e"] in temp:
                            print(temp)
                        if len(decoded) > max_len:
                            max_len = len(decoded)
                        break
                    max = len(decoded)
                # if len(decoded) == len(text):
                #     return("".join([chr(i) for i in decoded]))
    return(max, len(text))

def attempt1(var = None, file = "files/p059_cipher.txt"):
    if var == None:
        var = 0
    answer = 0
    f = open(file)
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    text = f.read()
    text = text.split(",")
    text = [int(i) for i in text]

    print(len(text))
    text = np.array(text)
    for j in range(3):
        temp = []
        for i in range(j,len(text),3):
            temp.append(text[i])
        temp = np.array(temp)
        unique, counts = np.unique(temp, return_counts=True)
        print(np.asarray((unique, counts)).T)
        print(" ")
    
    i_s = [32 ^ 68]
    j_s = [32 ^ 88]
    k_s = [32 ^ 80]
    for i in i_s:
        temp1 = np.where(text % 3 == 0, text ^ i, text)
        for j in j_s:
            temp2 = np.where(temp1 % 3 == 1, temp1 ^ j, temp1)
            for k in k_s:
                temp3 = np.where(temp1 % 3 == 2, temp2 ^ k, temp2)
                
                print("".join([chr(i) for i in temp3]))
                print([i,j,k])
    return answer

test(solution,1)