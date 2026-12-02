import sys

input_data = sys.stdin.read().split()
N = int(input_data[0])
M = int(input_data[1])
K = int(input_data[2])
vi_tri = [int(x) for x in input_data[3:3+M]]
sang = [False] * (N + 1)
so_den = 0
idx = 1

for x in vi_tri:
    for i in range(max(1, x - K), min(N, x + K) + 1):
        sang[i] = True

while idx <= N:
    if sang[idx] == True:
        idx += 1
    else:
        so_den += 1
        idx += 2 * K + 1
        
print(so_den)