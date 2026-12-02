import sys

input_data = sys.stdin.read().split()

M = int(input_data[0])
N = int(input_data[1])

for i in range(N):
    A = [int(input_data[i+2+j*N]) for j in range(M)]
    print(*A)