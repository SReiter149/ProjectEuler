
from pathlib import Path
import sys

ROOT = Path(sys.argv[0]).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from usefulFunctions import sieveOfEratosthenes, powersOverModulus
from tqdm import tqdm

def exploration():
    print(factor(1777))
    print(powersOverModulus(1777, 1_250_000, 10**8))
    for i in tqdm(range(1, 10**8)):
        if powersOverModulus(1777, i, 10**8) == 1777:
            tqdm.write(str(i))
    


def attempt1():
    exponent = 1777
    for i in tqdm(range(1855-2)):
        exponent = powersOverModulus(1777, exponent, 1_250_000)
    return powersOverModulus(1777, exponent, 10**8)

if __name__ in ('__main__','sage.all'):
    # exploration()
    print(attempt1())