from tqdm import tqdm

# ANSWER: 336108797689259276 

def precalculations():
    b,N = var('b N')
    solutions = solve(b^2 + b + 1 - N == 0, b)
    print(solutions)
    print()



def attempt1(N):
    # correct but kinda brute force
    terms = set([1])
    b = 2
    while True:
        e = 3
        while True:
            term = (b**e - 1)/(b - 1)
            if term >= N:
                break 
            terms.add(term)
            e += 1
        if e == 3:
            break
        b += 1
    answer = sum(terms)
    return answer, terms

def attempt2(N):
    # assuming that 31, 8191 are the only double counted
    # https://en.wikipedia.org/wiki/Goormaghtigh_conjecture
    # the idea is here, it doesn't quite work
    answer = 1
    double_counted_terms = set()
    b_max = (sqrt(4*N-3) - 1)/2
    for b in tqdm(range(2, int(b_max) + 1), desc = 'b iteration'):
        e_max = int(log(N*(b-1) + 1, b))
        assert (b^e_max / (b-1) < N), f"b = {b}, e_max = {e_max}, N = {N}"
        term = ((b^e_max - b^3) - (b-1)*(e_max - 2))/((b-1)^2)
        answer += term

        term2 = 0
        e = 3
        while True:
            addend = (b**e - 1)/(b - 1)
            term2 += (b**e - 1)/(b - 1)
            if addend >= N:
                break 
            e += 1
        
        assert term == term2, f"term = {term}, term2 = {term2}, difference = {term2 - term}"
    if N > 31:
        answer -= 31 
    if N > 8191:
        answer -= 8191
    return answer

if __name__ == "__main__":
    # precalculations()

    # answer, terms = attempt1(10**12)
    # print(answer, len(terms))

    answer = attempt2(10**12)
    print(answer)

