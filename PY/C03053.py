import math
import sys

Max = 10**4 + 1
is_prime = [True] * (Max + 1)
is_prime[0] = is_prime[1] = False

for i in range(2, int(math.sqrt(Max)) + 1):
    if is_prime[i]:
        is_prime[i * i:Max + 1:i] = [False] * ((Max - i * i) // i + 1)
        
input_data = sys.stdin.read().split()
for i in range(1, int(input_data[0]) + 1):
    ket_qua = []
    N = int(input_data[i])
    for p in range(2, N // 2 + 1):
        q = N - p
        if is_prime[p] and is_prime[q] and p + q == N:
            ket_qua.append(f"{p} {q}")
    print(*ket_qua)