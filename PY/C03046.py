import sys

input_data = sys.stdin.read().split()
T = int(input_data[0])

for i in range(1,T+1):
    N = int(input_data[i])
    nua_so = (N+1)//2
    ket_qua = []
    for x in range(10**(nua_so-1), 10**nua_so):
        s = str(x)
        if '4' in s:
            continue
        so = s + (s[::-1] if N % 2 == 0 else s[:-1][::-1])
        
        if sum(int(n) for n in so) % 10 == 0:
            ket_qua.append(int(so))
    print(*ket_qua)