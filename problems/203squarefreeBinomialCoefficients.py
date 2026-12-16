from usefulFunctions import primeFactorize, sieveOfEratosthenes

rowNum = 1
row = [1,1]
uniqueNums = set()
maxRow = 51
while rowNum < maxRow - 1:
    newRow = [1]
    newRow.extend([row[i]+row[i+1] for i in range(len(row)-1)])
    newRow.append(1)
    print(newRow)
    row = newRow
    rowNum += 1
    uniqueNums.update(newRow)

uniqueNums = list(uniqueNums)
primes = sieveOfEratosthenes(maxRow)

answer = 0
answers = []
for num in list(uniqueNums):
    if all(x == 0 or x == 1 for x in primeFactorize(num, primes)[0]):
        answer += num
        answers.append(num)

print(answer, answers)


