# ANSWER:
from pathlib import Path
import sys

ROOT = Path(sys.argv[0]).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from usefulFunctions import sieveOfEratosthenes
from tqdm import tqdm

def attempt1():
    pass

if __name__ in ('__main__','sage.all'):
    attempt1()  