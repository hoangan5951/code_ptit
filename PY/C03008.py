import sys


def so_nguyen_to(num):
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True

input_data = sys.stdin.read().split()

if input_data:
    n = int(input_data[0])
    ket_qua = []
    p = 2
    
    while True:
        so_hoan_hao = (2**(p-1)*((2**p)-1)) # Định lý Euclid - Euler
        
        if so_hoan_hao >= n:
            break
        if so_nguyen_to and so_nguyen_to((2**p)-1):
            ket_qua.append(str(so_hoan_hao))
            
        p += 1
    if ket_qua:
        print(" ".join(ket_qua))