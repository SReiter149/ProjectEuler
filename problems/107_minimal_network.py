"""
PROBLEM:
a 6K text file containing a network with forty vertices, and given in matrix form, find the maximum saving which can be achieved by removing redundant edges whilst ensuring that the network remains connected.
ANSWER: 259679?
COMPLEXITY:
"""
from useful_functions import test
import numpy as np

def find_max(numbers, cap):
    maximum, index = 0,(0,0)
    for i, row in enumerate(numbers):
        if cap > max(row) > maximum:
            maximum = max(row)
            index = (i, row.index(maximum))
    return maximum, index

def find_triangle(numbers, index):
    for i in range(len(numbers[index[0]])):
        if numbers[index[0]][i] != 0:
            if numbers[i][index[1]] != 0:
                return (index, (index[0], i), (i, index[1]))
    return False

def brute_force(file = "files/p107_network.txt"):
    f = open(file)
    og_network = []
    change_network = []
    length = 1
    answer = 0
    cap = 1000
    for line in f.readlines():
        og_network.append([int(i) if i != "-" else 0 for i in line.strip("\n").split(",") ])
        change_network.append([int(i) if i != "-" else 0 for i in line.strip("\n").split(",") ][:length])
        length += 1
    while cap != 6:
        max_num, index = find_max(change_network, cap)
        print(cap)
        triangle = find_triangle(og_network, index)
        if triangle:
            answer += max_num
            change_network[index[0]][index[1]] = 0
            og_network[index[0]][index[1]] = 0
            og_network[index[1]][index[0]] = 0 
        else:
            cap -= 1
            
    print(og_network)
    return answer

def prims_algorithm(file = "files/p107_network.txt"):
    f = open(file)
    network = []
    for line in f.readlines():
        network.append([int(i) if i != "-" else np.Infinity for i in line.strip("\n").split(",")])
    network = np.array(network)
    og_network_size = np.ma.masked_invalid(network).sum()//2
    print(og_network_size)
    edge_sum = 0
    SIZE = network.shape[0]
    connected_vertices = [0]
    while len(connected_vertices) != SIZE:
        minimum_edge, edge_index = min([(network[x][y], (y,x)) for x in connected_vertices \
            for y in range(SIZE) if y not in connected_vertices and network[x][y] != np.Infinity])
        """
        # small bug some where in here, found a solution above which is the same solution but no bug.
        minimum_edge = np.Infinity
        edge_index = 0,0
        for vertex in connected_vertices:
            print(min(network[:,vertex]))
            if min(network[:,vertex]) <= minimum_edge:
                if np.where(network[:,vertex] == min(network[:,vertex]))[0][0] not in connected_vertices:
                    minimum_edge = min(network[:,vertex])
                    edge_index = np.where(network[:,vertex] == minimum_edge)[0][0], vertex
        """
        connected_vertices.append(edge_index[0])
        network[edge_index[0], edge_index[1]] = np.Infinity
        network[edge_index[1], edge_index[0]] = np.Infinity
        # print(edge_index[0], minimum_edge)
        edge_sum += minimum_edge
        print(minimum_edge, edge_index,sorted(connected_vertices))
    # print(network)
    return int(og_network_size - edge_sum)



    print(network)


def eligant_solution():
    pass

if __name__ == "__main__":
    test(prims_algorithm,1)
    # print()
    # test(eligant_solution,1)

"""
NOTES:
basically find the minimum spanning tree of the given graph!
https://www.ivl-projecteuler.com/overview-of-problems/35-difficulty/problem-107
https://en.wikipedia.org/wiki/Prim%27s_algorithm
https://en.wikipedia.org/wiki/Minimum_spanning_tree
"""