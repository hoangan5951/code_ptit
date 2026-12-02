import math
import sys

input_data = sys.stdin.read().split()
T = int(input_data[0])
idx = 1

for _ in range(T):
    N = int(input_data[idx])
    A = [int(x) for x in input_data[idx+1:idx+1+N]]
    idx += N+1
    B = [A[0]]*(N+1)
    B[N] = A[N-1]
    
    for i in range(1,N):
        B[i] = math.lcm(A[i-1], A[i])
    print(*B)