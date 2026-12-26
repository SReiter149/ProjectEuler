# ANSWER: 378158756814587
from pathlib import Path
import sys

ROOT = Path(sys.argv[0]).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from usefulFunctions import sieveOfEratosthenes
from tqdm import tqdm

def explore():
    sum = 0
    for j in range(1, 11):
        for i in range(1, j+1):
            sum += i^2
    print(f'total of length 4 with leading 0: {sum}')

    sum = 0
    for j in range(0, 11):
        intermediate_sum = (10 - j) * (10 - j + 1) / 2
        sum += intermediate_sum^2 

    print(f'total of length 5 with leading 0: {sum}')
def attempt1():
    M = Matrix(ZZ,
        [
            [max(0, 9 - i - j + 1) for j in range(10)] for i in range(10)
        ]
    )

    for digits in range(4, 21):
        M_new = zero_matrix(10, 10)
        for i in range(10):
            for j in range(10):
                for k in range(0, (9-i-j) + 1):
                    M_new[i,j] += M[j,k]
        M = M_new 


    print(sum(M[1:, :].coefficients()))

if __name__ in ('__main__','sage.all'):
    # explore()
    attempt1()