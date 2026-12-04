"""
PROBLEM: How many distinct sets containing each of the digits one through nine exactly once contain only prime elements?
ANSWER: 44680
COMPLEXITY:
"""
from useful_functions import test, sieve_of_eratosthenes
from itertools import permutations
import pickle


def brute_force():
    found_solutions = set()
    primes = sieve_of_eratosthenes(10**9)
    is_prime = [False] * 10**9
    for prime in primes:
        is_prime[prime] = True
    print("set up done")


    def recursive(found_so_far, terms_left):
        for i in range(1, len(terms_left) + 1):
            n = int("".join(terms_left[:i]))
            if is_prime[n]:
                found_so_far.add(n)
                if i == len(terms_left):                                                        
                    found_solutions.add(frozenset(found_so_far))
                else:
                    recursive(found_so_far.copy(), terms_left[i:])

    for perm in permutations(['1','2','3','4','5','6','7','8','9']):
        # print(perm, found_solutions)
        recursive(set(), perm)
    return len(found_solutions)

def recursive(possible_primes, integers_left, solutions = 0):
    while possible_primes:
        x = possible_primes.popitem()
        # print(type(x[1]), x[1], integers_left)
        if x[1] == integers_left:
            print("here1")
            solutions += 1
        
        elif x[1].issubset(integers_left):
            print("here")
            solutions += recursive(possible_primes=possible_primes.copy(), integers_left = integers_left - x[1], solutions=solutions)
    print(solutions)
    return solutions

def preprocess(file = "files/p188_valid_primes.pkl"):
    possible_primes = {}
    primes = sieve_of_eratosthenes(10**9)
    print(f"found primes {len(primes)}")
    for prime in primes:
        temp_list = list(str(prime))
        temp_set = set(temp_list)
        if "0" not in temp_set:   
            if len(temp_list) == len(temp_set):
                possible_primes[prime] = temp_set
    print(possible_primes)
    f = open(file, "wb")
    pickle.dump(possible_primes, f)
    f.close()
    
def eligant_solution(file = "files/p188_valid_primes.pkl"):
    f = open(file, "rb")
    possible_primes = pickle.load(f)
    set_count = {}

    # print(possible_primes, len(possible_primes))    
    return recursive(possible_primes = possible_primes, integers_left={'1','2','3','4','5','6','7','8','9'})



if __name__ == "__main__":
    test(brute_force,1)
    # print()
    # preprocess()
    # test(eligant_solution,1)

"""
NOTES: recursive solution didn't work
the brute force solution shouldn't work given that it has found sets that just aren't allowed but I don't know where the error is
"""