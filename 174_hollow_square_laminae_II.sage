# ANSWER: 209566

from tqdm import tqdm
import cProfile
import pstats

def attempt1(cap = 1_000_000):
    N_dict = {i:0 for i in range(0, 100)}
    known_values = {
        8:1,
        32:2,
    }
    for t in tqdm(range(4, cap + 1, 4)):
        laminae_type = 0
        t_divisors = divisors(t)
        for d in t_divisors[: len(t_divisors)//2]:
            if (d % 2 == 0) and (t/d % 2 == 0):
                # m = d / 2
                # n = t/(2 * d)
                # if (m % 2 == n % 2):
                laminae_type += 1
        if t in known_values.keys():
            assert laminae_type == known_values[t], f"for t = {t}, laminae_type should be {known_values[t]}, is instead {laminae_type}"
        # if laminae_type == 15:
        #     print(t)
        if laminae_type <= 100:
            N_dict[laminae_type] += 1
    print(N_dict)
    assert N_dict[15] == 832, f"N(15) should be 832, instead have {N_dict[15]}"
    
    answer = 0
    for i in range(1, 11):
        answer += N_dict[i]
    return answer

def explore():
    print(divisors(245)) # 
    print(divisors(32448))
    print(divisors(49005)) # 

def attempt2(cap = 1_000_000):
    max_L_t = (1,1)
    answer = 0
    for t in tqdm(range(1, (cap//4) + 1)):
        # iterating through t/4 since we know only multiples of 4 can possibly work
        L_t = number_of_divisors(t) // 2
        if 1 <= L_t <= 10:
            answer += 1
        if L_t > max_L_t[0]:
            max_L_t = (L_t, t)
    print(f'the maximum is L({max_L_t[1]}) = {max_L_t[0]}')
    return answer

if __name__ in ('__main__','sage.all'):
    pr = cProfile.Profile()
    pr.enable()

    # explore()
    answer = attempt2(100_000_000)

    pr.disable()
    pstats.Stats(pr).strip_dirs().sort_stats('cumulative').print_stats(int(10))
    print(answer)