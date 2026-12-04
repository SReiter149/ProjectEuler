# Answer: 1918080160

def attempt2(DAYS):
    # 0 = ontime or late
    # 1 = absent
    # -1 = anything
    yesterday_late = {(0,0): 2,(0,1): 1,(1,0): 1,(1,1): 0}
    yesterday_no_late = {(0,0): 1,(0,1): 1,(1,0): 1,(1,1): 1}

    for i in range(DAYS - 2):
        today_no_late = dict()
        today_no_late[(0,0)] = yesterday_no_late[(0,0)] + yesterday_no_late[(1,0)]
        today_no_late[(1,0)] = yesterday_no_late[(0,1)] + yesterday_no_late[(1,1)]
        today_no_late[(0,1)] = yesterday_no_late[(0,0)] + yesterday_no_late[(1,0)]
        today_no_late[(1,1)] = yesterday_no_late[(0,1)]

        today_late = dict()
        today_late[(0,0)] = yesterday_late[(0,0)] + yesterday_no_late[(0,0)] + yesterday_late[(1,0)] + yesterday_no_late[(1,0)]
        today_late[(1,0)] = yesterday_late[(0,1)] + yesterday_late[(1,1)] +  yesterday_no_late[(0,1)] + yesterday_no_late[(1,1)]
        today_late[(0,1)] = yesterday_late[(1,0)] + yesterday_late[(0,0)]
        today_late[(1,1)] = yesterday_late[(0,1)]

        yesterday_late = today_late.copy()
        yesterday_no_late = today_no_late.copy()
    print(sum(today_no_late.values()) + sum(today_late.values()))

def attempt1(DAYS):
    # 0 = on time
    # 1 = absent
    # 2 = late
    last_day_prizes_with_late = [[0,2],[1,2],[2,0],[2,1]]
    last_day_prizes_without_late = [[0,0],[0,1],[1,0],[1,1]]
    for i in range(DAYS -2):
        today_prizes_with_late = []
        today_prizes_without_late = []
        for prize in last_day_prizes_with_late:
            today_prizes_with_late.append(prize + [0])
            if prize[-1] != 1 or prize[-2] != 1:
                today_prizes_with_late.append(prize + [1])
        for prize in last_day_prizes_without_late:
            today_prizes_with_late.append(prize + [2])
            today_prizes_without_late.append(prize + [0])
            if prize[-1] != 1 or prize[-2] != 1:
                today_prizes_without_late.append(prize + [1])

        last_day_prizes_with_late = today_prizes_with_late
        last_day_prizes_without_late = today_prizes_without_late
    print(len(last_day_prizes_with_late + last_day_prizes_without_late))

# attempt1(15)
attempt2(300)