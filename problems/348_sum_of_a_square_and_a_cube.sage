# ANSWER: 1004195061

from tqdm import tqdm
import cProfile
import pstats

def is_palindrome(n):
    # assumes n > 1
    return str(n) == str(n)[::-1]


def generate_palindromes():
    length = 1
    while True:
        if length == 1:
            for i in range(10):
                yield i
        elif length % 2 == 1:
            base_length = length // 2 
            for base in range(10^(base_length-1), 10^(base_length)):
                for middle in range(0, 10):
                    digits = str(base) + str(middle) + str(base)[::-1]
                    yield int(digits)
        else: 
            base_length = length // 2
            for base in range(10^(base_length-1), 10^(base_length)):
                digits = str(base) + str(base)[::-1]
                yield(int(digits))
        length += 1

def generate_palindromes2():
    length = 1
    while True:
        if length == 1:
            for i in range(10):
                yield i
        elif length % 2 == 1:
            base_length = length // 2 
            for base in range(10^(base_length-1), 10^(base_length)):
                palindrome = base * 10^(base_length+1)
                d = base
                for i in range(base_length-1, -1, -1):
                    d, n = divmod(d, 10)
                    palindrome += n * 10^i
                yield(palindrome)
                for middle in range(1, 10):
                    palindrome += 1 * 10^(base_length) # increment the middle digit
                    yield palindrome
        else: 
            base_length = length // 2
            for base in range(10^(base_length-1), 10^(base_length)):
                palindrome = base * 10^(base_length)
                d = base
                for i in range(base_length-1, -1, -1):
                    d, n = divmod(d, 10)
                    palindrome += n * 10^i
                yield(palindrome)
        length += 1

            
def exploration():
    print(factor(5229225))
    print(f'which is ({factor(2285)})^2 + ({factor(20)})^3')
    print(f'which is ({factor(2223)})^2 + ({factor(66)})^3')
    print(f'which is ({factor(1810)})^2 + ({factor(125)})^3')
    print(f'which is ({factor(1197)})^2 + ({factor(156)})^3')

def attempt1():
    # brute force attempt on the square + cubing
    max_val = 1
    palindrome_count = dict()
    good_palindromes = []

    pbar = tqdm(desc="good=0", unit=" max", dynamic_ncols=True)
    while True:
        numbers = [max_val^2 + max_val^3]

        for s in range(0,max_val):
            n = s^2 + max_val^3
            numbers.append(n)
        
        for c in range(0,max_val):
            n = s^max_val + c^3
            numbers.append(n)

        for n in numbers:
            if is_palindrome(n):
                if n in palindrome_count.keys():
                    palindrome_count[n] += 1
                    if palindrome_count[n] >= 2:
                        tqdm.write(f'count for {n} is {palindrome_count[n]}')
                    if palindrome_count[n] == 4:
                        good_palindromes.append(n)
                    if palindrome_count[n] == 5:
                        good_palindromes.remove(n)
                else:
                    palindrome_count[n] = 1

        pbar.n = max_val
        pbar.set_description(f"good={len(good_palindromes)}")
        pbar.refresh()
        if len(good_palindromes) >= 5:
            pbar.close()
            return sum(sorted(good_palindromes)[:5])

        max_val += 1
def count_palindrome(palindrome):
    count = 0
    c = 0
    while c^3 < palindrome: 
        d = palindrome - c^3
        if isqrt(d)**2 == d:
            count += 1
        c+= 1
    return count
def attempt2(length = 5, verbose = False):
    good_palindromes = []
    if verbose:
        pbar = tqdm(desc="good=0", unit=" palindromes", dynamic_ncols=True)
    for index, palindrome in enumerate(generate_palindromes2()):
        count = count_palindrome(palindrome)
        if verbose:
            pbar.n = index
            pbar.set_description(f"good={len(good_palindromes)}")
            pbar.refresh()
            if (count == 3):
                tqdm.write(f'so close :( {palindrome} the count is {count}')
            if count == 4:
                tqdm.write(f'found a good one! {palindrome}')
            if count > 4:
                tqdm.write(f'dang overshot! {palindrome} the count is {count}')
        if count == 4:
            
            good_palindromes.append(palindrome)
            if len(good_palindromes) == length:
                return sum(good_palindromes)



print('hello world1')

if __name__ in ('__main__','sage.all'):
    # exploration()
    # attempt1()
    # generator = generate_palindromes2()
    # for palindrome in range(200):
    #     print(next(generator))
    print('hello world2')
    pr = cProfile.Profile()

    # pr.runctx('attempt2(1)', globals(), locals())
    # pstats.Stats(pr).strip_dirs().sort_stats('cumulative').print_stats(5)

    pr = cProfile.Profile()
    pr.enable()
    answer = attempt2(5)
    pr.disable()
    pstats.Stats(pr).strip_dirs().sort_stats('cumulative').print_stats(int(10))
    print(answer)
