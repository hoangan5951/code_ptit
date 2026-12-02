import sys

input_data = sys.stdin.read().split()

T = int(input_data[0])
idx = 1

for _ in range(T):
    N = int(input_data[idx])
    p = int(input_data[idx + 1])
    idx += 2
    ket_qua = 0
    
    while N > 0:
        ket_qua += N // p
        N //= p
        
    print(ket_qua)