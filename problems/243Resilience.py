# answer: 892371480

from usefulFunctions import totient, sieveOfEratosthenes, primeFactorize
from matplotlib import pyplot as plt

primes = sieveOfEratosthenes(1000)
graphs = []
i = 210

# print(primeFactorize(2310, primes))
# print(primeFactorize(2730, primes))
# print(primeFactorize(4620, primes))
# print(primeFactorize(5460, primes))
# print(primeFactorize(6930, primes))
print(primeFactorize(9699690, primes))
print(primeFactorize(892_371_480, primes))



def test(i):
    result = totient(i,primes)/(i-1)
    return result < 15499/94744, totient(i,primes)/(i-1)


def graph(graphs):
    plt.plot(graphs)
    plt.show()

print(test(510510))

i = 9_699_690
while i < 1_000_000_000:
    TF, results = test(i)
    graphs.append((i, results))
    if TF:
        print(i)
        break
    i += 9_699_690

# graph(graphs)
