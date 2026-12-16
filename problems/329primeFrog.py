from useful_functions import sieve_of_eratosthenes

primes = sieve_of_eratosthenes(500)
print(primes)

def findHeatMap():
    heatMap = [0 for i in range(500)]
    nonPrimeMap = [2 if i+1 in primes else 1 for i in range(500)]
    primeMap = [1 if i+1 in primes else 2 for i in range(500)]
    sequence = [primeMap, primeMap, primeMap, primeMap, nonPrimeMap, nonPrimeMap, primeMap, primeMap, primeMap, nonPrimeMap, primeMap, primeMap, nonPrimeMap, primeMap, nonPrimeMap]
    print(primeMap)
    probabilities = [0 for i in range(500)]
    for n in range(0,500):
        startStep = [0 for i in range(500)]
        startStep[n] = 2 ** 14
        croak = sequence[0]
        probability = sum([x*y for x,y in zip(croak, startStep)])
        for croak in sequence[1:]: 
            endStep = [0 for i in range(500)]
            for j in range(0, 500):
                if j == 0:
                    endStep[1] += startStep[0]
                elif j == 499:
                    endStep[498] += startStep[499]
                else:
                    endStep[j+1] += startStep[j] / 2
                    endStep[j-1] += startStep[j] / 2
            probability *= sum([x*y for x,y in zip(croak, endStep)])
            # map = [x+y for x,y in zip(map, endStep)]
            startStep = endStep.copy()
        probabilities[n] = probability
    print(probabilities), print(3 ** 15 * 2 ** 14)


findHeatMap()


