import math
import sys

input_data = sys.stdin.read().split()
T = int(input_data[0])
idx = 1
for _ in range(T):
    n, m = int(input_data[idx]), int(input_data[idx + 1])
    idx += 2
    
    if n > m:
        n, m = m, n
    
    ket_qua = n
    for i in range(n, m + 1):
        ket_qua = ket_qua * i // math.gcd(ket_qua, i)
    print(ket_qua)