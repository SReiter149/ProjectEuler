"""
PROBLEM:
A row measuring seven units in length has red blocks with a minimum length of three units placed on it, such that any two red blocks are separated by at least one grey square. 
How many ways can a row measuring fifty units in length be filled?
ANSWER: 16475640049
COMPLEXITY:
"""
from useful_functions import test

def brute_force(block_size = 50):
    current_row = {(1,1,1), (0,0,0)}
    for i in range(4, block_size + 1):
        block_ways = set()
        for way in current_row:
            block_ways.add(way + (0,))
            if way[-1] == 1:
                block_ways.add(way + (1,))
            elif way[-1] == 0:
                if way[-2] == 0:
                    if way[-3] == 0:
                        block_ways.add(way[:-2] + (1,1,1))
        current_row = block_ways
        print(i, len(block_ways))
    # print(ways)
    return len(block_ways)

def pattern(block_size = 50):
    ways = [1,1]
    adds = [0,1,1,0,-1,-1]
    for i in range(block_size -2):
        ways.append(ways[-1] + ways[-2] + adds[i % 6])
    print(ways)

def eligant_solution(block_size = 50):
    condition = [1,0,0,1] #ends red, ends 1 black, ends 2 black, ends 3 black
    for i in range(block_size -3):
        print(condition)
        condition = [condition[0] + condition[3], condition[0], condition[1], condition[2] + condition[3]]
    return sum(condition)



if __name__ == "__main__":
    test(brute_force,1, 50)
    # print()
    test(eligant_solution,1, 50)

"""
NOTES:
"""