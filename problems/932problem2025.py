import math
sum = 0
for i in range(4, 10 ** 8 ):
    square = i ** 2
    strSquare = str(square)
    for n in range(len(strSquare) // 2, int(math.ceil(len(strSquare)/2)) + 1):
        if strSquare[n] != "0":
            a = int(strSquare[0:n])
            b = int(strSquare[n:])
            if (a+b) ** 2 == square:
                sum += square
                print(n, square)
print(sum)
    