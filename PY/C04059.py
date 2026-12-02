import sys

input_data = sys.stdin.read().split()
T = int(input_data[0])
idx = 1
F = [0]*93
F[1] = F[2] = 1

for i in range(3, 93):
    F[i] = F[i-1] + F[i-2]

for _ in range(T):
    a, b = int(input_data[idx]), int(input_data[idx+1])
    idx += 2
    print(*F[a:b+1])