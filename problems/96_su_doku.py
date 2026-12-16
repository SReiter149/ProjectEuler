"""
PROBLEM: By solving all fifty puzzles find the sum of the 3-digit numbers found in the top left corner of each solution grid; for example, 483 is the 3-digit number found in the top left corner of the solution grid above.
ANSWER:
COMPLEXITY:
"""
from useful_functions import test
import numpy as np

def complete(possibles):
    for i in range(9):
        for j in range(9):
            if possibles[i][j].count(1) > 1:
                print("not complete")
                return False
            if possibles[i][j].count(1) == 0:
                print("ohh no you messed up!")
                return False
    return True
    
def brute_force(file = "files/p096_sudoku.txt"):
    #!!!!!!!
    #DOESNT WORK!!!!! 
    #!!!!!!!

    #load puzzles
    f = open(file)
    for _ in range(50):
        #set up puzzle
        puzzle_num = f.readline()
        sudoku = []
        possibles = [[[0,1,1,1,1,1,1,1,1,1] for i in range(9)] for j in range(9)]
        for i in range(9):
            sudoku.append(list(f.readline().strip()))
        sudoku = np.array(sudoku, dtype = int)
        nonzeros = np.nonzero(sudoku)

        #simple elimination
        for i in range(len(nonzeros[0])):
            x,y = nonzeros[0][i], nonzeros[1][i]
            value = sudoku[x][y]
            for i in range(9):
                possibles[x][i][value] = 0
                possibles[i][y][value] = 0
            for a in range(3 *(x//3), 3*(x//3) + 3):
                for b in range(3 * (y//3), 3*(y//3) + 3):
                    possibles[a][b][value] = 0
            possibles[x][y] = [1 if i == value else 0 for i in range(10)]
        if complete(possibles):
            print("simple elimination")
            break   

        #hidden single
        for row_num in range(9):
            row = possibles[row_num]
            for value in range(1,10):
                values = [a[value] for a in row]
                if values.count(1) == 1:
                    location = values.index(1)
                    for column_num in range(9):
                        possibles[row_num][column_num][value] = 0
                    possibles[row_num][location] = [1 if i == value else 0 for i in range(10)]


        for column_num in range(9):
            column = [row[column_num] for row in possibles]
        if complete(possibles):
            print("hidden single")
            break 

def eligant_solution(file = "files/p096_sudoku.txt"):
    def findNextCellToFill(grid, i, j):
        for x in range(i, 9):
            for y in range(j, 9):
                if grid[x][y] == 0:
                    return x, y
        return -1, -1

    def isValid(grid, i, j, n):
        if all([n != grid[i][x] for x in range(9)]):
            if all([n != grid[x][j] for x in range(9)]):
                X0, Y0 = 3 * (i // 3), 3 * (j // 3)
                for x in range(X0, X0 + 3):
                    for y in range(Y0, Y0 + 3):
                        if grid[x][y] == n:
                            return False
                return True
        return False

    def solveSudoku(grid, i=0, j=0):
        i, j = findNextCellToFill(grid, i, j)
        if i == -1:
            return True # If there is no next cell.
        for n in range(1, 10):
            if isValid(grid, i, j, n):
                grid[i][j] = n
                if solveSudoku(grid):
                    return True # If Su Doku is solved.
                grid[i][j] = 0
        return False # This is were recursion happens
    result = 0
    f = open(file)
    for _ in range(50):
        #set up puzzle
        puzzle_num = f.readline()
        sudoku = []
        for i in range(9):
            sudoku.append(list(f.readline().strip()))
        sudoku = np.array(sudoku, dtype = int)
        solveSudoku(sudoku)
        print(sudoku)
        result += 100 * sudoku[0][0] + 10 * sudoku[0][1] + sudoku[0][2]
    return result


if __name__ == "__main__":
    # test(brute_force,1)
    test(eligant_solution,1)

"""
NOTES: 
https://www.youtube.com/watch?v=ek8LDDt2M44

"""