"""
PROBLEM:
Find the smallest member of the longest amicable chain with no element exceeding one million.
"""

"""
ANSWER:
COMPLEXITY: O(nlogn)
"""

import time
from useful_functions import test, sieve_of_eratosthenes
from functools import reduce
import numpy as np
# import numpy as np
# np.set_printoptions(threshold= sys.maxsize)
# np.set_printoptions(linewidth=np.inf)
# import math
# from itertools import permutations, enumerate



def brute_force(cap = 10**6):
    answer = [0, 0] # length, min value
    checks = [1,0] * (cap // 2 + 1)
    checks[0] = checks[1] = 0
    sums = [1] * (cap + 1)

    for x in range(2,int(cap/2) + 1):
        for y in range(x+ x,int(cap)+1, x):
            sums[y] += x
    
    print('sums found')
    for i in range(2, cap, 2):
        if checks[i] == 1:
            chain = [i]
            checks[i] = 0
            while True:
                # print(chain)
                temp = sums[chain[-1]]
                if temp > cap:
                    break            
                if checks[temp] == 0:
                    if temp in chain:
                        chain = chain[chain.index(temp): ]
                        if len(chain) > answer[0]:
                            print(chain)
                            answer = [len(chain), min(chain)]
                    break
                checks[temp] = 0
                chain.append(temp)
    return answer

def eligant_solution():
    pass

if __name__ == "__main__":
    # print(sum_factors(220))
    test(brute_force,1, 1000000)
    # print()
    # test(eligant_solution,1)

"""
NOTES:


"""