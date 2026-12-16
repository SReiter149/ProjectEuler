import sys
sys.set_int_max_str_digits(10000)

def A(M,N):
    memory = {}
    values = []
    for m in range(M+1):
        for n in range(N+1):
            values.append((m,n))
    while values:
        # print(values)
        for value in values:
                m = value[0]
                n = value[1]
                if m == 0:
                    memory[(m,n)] = (n+1) % (14**8)
                    values.remove(value)
                elif m == 1:
                    memory[(m,n)] = (n+2) % (14**8)
                    values.remove(value)
                elif m == 2:
                    memory[(m,n)] = ( m + 2*n + 1) % (14**8)
                    values.remove(value)
                elif m == 3:
                    memory[(m,n)] = pow(2, n+3, 14 ** 8) - 3
                    values.remove(value)
                elif m == 4:
                    exponent = 2
                    for i in range(n-1):
                        exponent = pow(2, exponent)
                    
                    memory[(m,n)] = pow(2, exponent, 14 ** 8) - 3 
                    values.remove(value)
                elif n== 0:
                    if (m-1,1) in memory.keys():
                        memory[(m,n)] = memory[(m-1,1)] % (14**8)
                        values.remove(value)
                    else:
                        values.append((m-1,1))
                else:
                    if (m,n-1) in memory.keys():
                        if ((m-1), memory[(m,n-1)]) in memory.keys():
                            memory[(m,n)] = (memory[((m-1), memory[(m,n-1)])]) % (14**8)
                            values.remove(value)
                        else:
                            values.append(((m-1), memory[(m,n-1)]))
                    else:
                        values.append((m,n-1))        
    return memory

# def pow(m,n):
#     2**

def A2(m,n):
    pass   
ackermann = A(4,6)
print("-----")
for i in sorted(ackermann):
    if i[1] <= 6:
        print((i, ackermann[i]), end=" ")