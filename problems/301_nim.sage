from tqdm import tqdm 
from usefulFunctions import fibonacci_generator

# ANSEWR: 2178309

def testing():
    print("---- understanding sage's xor ----")
    print(f"1^1 = {1^^1} should be 0")
    print(f"1^2^3 = {1^^2^^3} should be 0")
    print(f"3^6^9 = {3^^6^^9} should be 12")

def attempt1():
    answer = 0
    a = 1
    b = 2
    c = 3
    for n in tqdm(range(1, 2^30 + 1)):
        if (a ^^ (b) == (c)):
            # this condition is equal to n ^^ 2n ^^ 3n == 0 
            # these both take about 9 minutes
            answer += 1
        a += 1
        b += 2
        c += 3
    return answer

def attempt2():
    fib = fibonacci_generator()

    for i in range(1, 32):
        element = next(fib)
        print(f'the {i}th term of the fibonacci sequence is {element}')
    return element

    


if __name__ in ('__main__','sage.all'):
    testing()
    print(attempt2())