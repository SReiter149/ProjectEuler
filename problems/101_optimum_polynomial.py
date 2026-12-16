"""
PROBLEM:
We shall define OP(k, n) to be the nth term of the optimum polynomial generating function for the first k terms of a sequence. It should be clear that OP(k, n) will accurately generate the terms of the sequence for n ≤ k, and potentially the first incorrect term (FIT) will be OP(k, k+1); in which case we shall call it a bad OP (BOP).

Consider the following tenth degree polynomial generating function:

U(n) = 1 − n + n^2 − n^3 + n^4 − n^5 + n^6 − n^7 + n^8 − n^9 + n^10

Find the sum of FITs for the BOPs.
ANSWER:
37076114526

COMPLEXITY:
"""
from useful_functions import test
import numpy as np

def brute_force():
    pass

def generate_terms(n):
    terms = []
    for i in range(1,n+1):
        terms.append(1 - i + i**2 - i ** 3 + i ** 4 - i ** 5 + i ** 6 - i ** 7 + i ** 8 - i ** 9 + i ** 10)
    return terms

def eligant_solution():
    answer = 0
    terms = generate_terms(10)
    for length in range(1, 11):
        coefficients = np.empty((length,length), dtype = int)
        for j in range(1,length+1):
            coefficients[j-1] = [j ** power for power in range(0,length)]
        results = np.array(terms[:length])
        roots = np.linalg.solve(coefficients, results)
        next_term = 0
        for power in range(0,length):
            next_term += (length+1) ** power * roots[power]
        print(next_term)
        answer += next_term
    return int(answer)


    pass

if __name__ == "__main__":
    # test(brute_force,1)
    # print()
    test(eligant_solution,1)

"""
NOTES:
probably another solution with lagrange polynomials, but I liked the just solving a bunch of linear equations method. 
https://math.stackexchange.com/questions/3073083/how-to-reduce-matrix-into-row-echelon-form-in-numpy 
https://numpy.org/doc/stable/reference/generated/numpy.linalg.solve.html
https://www.youtube.com/watch?v=KUyfLdOt9cs&t=631s 
"""