from usefulFunctions import sieveOfEratosthenes
from tqdm import tqdm

# ANSWER = 1601912348822

# def p_iterator():
#     p_bases = [3,7,9,11]
#     addend = 0
#     while True:
#         for base in p_bases:
#             yield base + addend
#         addend += 10


def attempt1(cap = 10^7):
    primes = sieveOfEratosthenes(cap)[4:]
    print(primes[0:5])
    answer = 6 # p = 3 and 7, m = 1 and 5
    for p in tqdm(primes):
        for m in range(p):
            rhs = p // 10 + (p % 10) * m 
            if (rhs // p) * p == rhs:
                answer += m
                if p == 113:
                    assert m == 34, f'for p = 113, m should be 34, it is instead {m}'
                if p == 997:
                    assert answer == 39517, f'for primes < 1000, answer should be 39517, it is instead {answer}'
    return answer

def attempt2(cap = 10^7, debug = False):
    primes = sieveOfEratosthenes(cap)[4:]
    print(primes[0:5])
    answer = 6 # p = 3 and 7, m = 1 and 5
    for p in tqdm(primes,):
        # this is the simple case where we have p = p//10 + m
        if p % 10 == 1:
            answer += p - p//10
            continue

        # we are going to use the extended euclidean algorithm
        # https://en.wikipedia.org/wiki/Extended_Euclidean_algorithm
        r_list = [p, -(p % 10)]
        s_list = [1, 0]
        t_list = [0, 1]
        q_list = []

        while r_list[-1] != 1 or r_list[-1] == -1:
            q,r = divmod(r_list[-2], r_list[-1])
            if r < 0:
                q += 1
                r += abs(r_list[-1])
            s = (s_list[-2]) - (q * s_list[-1])
            t = (t_list[-2]) - (q * t_list[-1])

            r_list.append(r)
            s_list.append(s)
            t_list.append(t)
            q_list.append(q)

            if debug:
                tqdm.write(f'for p = {p}, r = {r_list}, s = {s_list}, t = {t_list}, q = {q_list}')

        m = (t_list[-1] * (p//10)) % p
        if debug:
            tqdm.write(f'for p = {p}, calculating m = ({t_list[-1]} * {p // 10}) % {p} = {(t_list[-1] * (p//10))} % {p} = {(t_list[-1] * (p//10)) % p}')
        answer += m
        if p == 113:
            assert m == 34, f'for p = 113, m should be 34, it is instead {m}'
        if p == 997:
            assert answer == 39517, f'for primes < 1000, answer should be 39517, it is instead {answer}'
    return answer

if __name__ in ('__main__','sage.all'):
    print(attempt2(debug = False))      