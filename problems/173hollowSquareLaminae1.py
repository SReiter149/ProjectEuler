# answer: 1572729
# time: 0.0009028911590576172
import time

t1 = time.time()
MAX = 1_000_000
answer = 0
for k in range(1, MAX):
    if k % 2 == 0:
        # n = k // 2
        kLaminae = (MAX//(4 *k) - 1) - (k) + 1
    else:
        # n = (k-1)//2
        kLaminae = (MAX//(4*k)) - (k + 1) + 1
    print(f"{k}-rings: {kLaminae}")
    if kLaminae > 0:
        answer += kLaminae
    else:
        break
print(answer)
print(time.time() - t1)
