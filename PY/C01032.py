import sys


def phan_tich(n):
    thua_so = []
    i = 2
    while i*i <= n:
        if n % i == 0:
            thua_so.append(i)
            n //= i
        else:
            i += 1
    if n > 1:
        thua_so.append(n)
    return list(dict.fromkeys(thua_so))

input_data = sys.stdin.read().split()

if input_data:
    
    T = int(input_data[0])
    
    for i in range(1, T+1):
        
        n = int(input_data[i])
        ket_qua = phan_tich(n)
        k = 1
        
        for l in ket_qua:
            k *= l
            
        print(k)