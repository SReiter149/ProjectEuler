"""
PROBLEM: Let (a, b, c) represent the three sides of a right angle triangle with integral length sides. It is possible to place four such triangles together to form a square with length c.

For example, (3, 4, 5) triangles can be placed together to form a 5 by 5 square with a 1 by 1 hole in the middle and it can be seen that the 5 by 5 square can be tiled with twenty-five 1 by 1 squares.

However, if (5, 12, 13) triangles were used then the hole would measure 7 by 7 and these could not be used to tile the 13 by 13 square.

Given that the perimeter of the right triangle is less than one-hundred million, how many Pythagorean triangles would allow such a tiling to take place?
ANSWER: 10057761 (12 seconds)
COMPLEXITY:
"""
from useful_functions import test
import sys
# print(sys.getrecursionlimit())
sys.setrecursionlimit(10000)


def brute_force(max_parimeter = 100_000_000):
    answer = 0
    triples = [[3,4,5]]
    class Tree:
        def __init__(self, fib_nums, pyth_nums):
            self.fib_nums = fib_nums
            self.pyth_nums = pyth_nums
            self.children = []
        
        def generate_new(self):
            child1 = [self.fib_nums[3], self.fib_nums[1]]
            child1.append(child1[-1] + child1[-2])
            child1.append(child1[-1] + child1[-2])
            pyth_nums1 = [child1[0] * child1[3], child1[1] * child1[2] * 2, child1[0] * child1[2] + child1[1] * child1[3]]
            self.children.append(Tree(child1, pyth_nums1))

            child2 = [self.fib_nums[3], self.fib_nums[2]]
            child2.append(child2[-1] + child2[-2])
            child2.append(child2[-1] + child2[-2])
            pyth_nums2 = [child2[0] * child2[3], child2[1] * child2[2] * 2, child2[0] * child2[2] + child2[1] * child2[3]]
            self.children.append(Tree(child2, pyth_nums2))

            child3 = [self.fib_nums[0], self.fib_nums[2]]
            child3.append(child3[-1] + child3[-2])
            child3.append(child3[-1] + child3[-2])
            pyth_nums3 = [child3[0] * child3[3], child3[1] * child3[2] * 2, child3[0] * child3[2] + child3[1] * child3[3]]
            self.children.append(Tree(child3, pyth_nums3))
            # print(self.fib_nums)
            # print(child1, child2, child3)
            # print(pyth_nums1, pyth_nums2, pyth_nums3)
            # print()
            # triples.extend([pyth_nums1, pyth_nums2, pyth_nums3])

            for child in self.children:
                if sum(child.pyth_nums) < max_parimeter:
                    triples.append(child.pyth_nums)
                    child.generate_new()

    generater = Tree([1,1,2,3], [3,4,5])
    generater.generate_new()
    # print(triples)
    for triple in triples:
        if triple[2] % abs(triple[0] - triple[1]) == 0:
            # print(triple)
            answer += max_parimeter // sum(triple)
    return answer

def eligant_solution(max_parimeter = 100_000_000):

    def generate_square(val1, val2):
        return [val1, val2, val1 + val2, val1 + 2 * val2]
    
    fib_squares = [[1,1,2,3]]
    answer = 0

    while fib_squares:
        cur_square = fib_squares.pop()
        triple =  [cur_square[0] * cur_square[3], cur_square[1] * cur_square[2] * 2, cur_square[0] * cur_square[2] + cur_square[1] * cur_square[3]]
        if sum(triple) < max_parimeter:
            fib_squares.append(generate_square(cur_square[3], cur_square[1]))
            fib_squares.append(generate_square(cur_square[3], cur_square[2]))
            fib_squares.append(generate_square(cur_square[0], cur_square[2]))
            if triple[2] % abs(triple[0] - triple[1]) == 0:
                print(sorted(triple))
                answer += max_parimeter // sum(triple)

    return answer

if __name__ == "__main__":
    # test(brute_force,1,1000)
    print()
    test(eligant_solution,1, 10000 )

"""
NOTES: 
https://www.youtube.com/watch?v=94mV7Fmbx88&t=371s&ab_channel=Mathologer
fibonacci squares are SOO COOL!!

only triangles that work are ones where B = A+1
"""