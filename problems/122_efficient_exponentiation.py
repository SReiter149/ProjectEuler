"""
PROBLEM
We shall define m(k) to be the minimum number of multiplications to compute nk; for example m(15) = 5. For 1 ≤ k ≤ 200, find ∑ m(k).
ANSWER: 1582
COMPLEXITY:
"""
from useful_functions import test, sieve_of_eratosthenes
from math import log2

def brute_force(cap = 200):
    answer = 0
    m = [[[{0}],0],[[{1}], 0]]
    for value in range(2,cap + 1):
        m.append([{}, value])
        for t1 in range(value):
            for x in m[t1][0]:
                if value - t1 in x:
                    if m[-1][1] > m[t1][1] + 1:
                        m[-1] = [[{value}.union(x)],m[t1][1] + 1]
                    elif m[-1][1] == m[t1][1] + 1:
                        m[-1][0].append({value}.union(x))
        print(m[-1][1])
        answer += m[-1][1]
    # print(m)
    return answer
    pass

def eligant_solution(cap = 200):
    primes = sieve_of_eratosthenes(cap)
    m = [9999] * (cap + 1)
    m[0] = m[1] = 0
    for i in range(len(primes)):
        m[primes[i]] = i + 1
    for i in range(int(log2(cap)) + 1):
        m[2 ** i] = i
    print(m)
    for j in range(2, cap + 1):
        i = 1
        while j * i <= cap:
            if m[j] + i - 1 < m[j * i]:
                m[j * i] = m[j] + i - 1
            i += 1
    print(m)
    print(m[15], m[cap])
    return sum(m)

if __name__ == "__main__":
    test(brute_force,1)
    # print()
    # test(eligant_solution,1)

"""
NOTES:
"""