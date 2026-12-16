
def test():
    import random
    times = []
    for i in range(500):
        distance = 50
        time = 0
        while distance != 0 and distance != 100:
            dice = random.randrange(0, 37)
            if dice == 0:
                distance += 2
            if dice == 36:
                distance -= 2
            time += 1
        times.append(time)
            
    print(times)
    print(sum(times)/ len(times))

def exact():
    print(25, 2 * 1/36 ** 25)
    print(26, 2 * (1/36 ** 25) * 34/36 * 25)
    print(27, 2 * (1/36 ** 26) * (1/36) * 25 + 2 * ((1/36) ** 25) * ((34/36)** 2))


exact()
# 25 = 1/36 ^ 25
# 25 = 1/36 ^ 25 * 34/36 