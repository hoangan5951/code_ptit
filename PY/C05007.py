import sys

input_data = sys.stdin.read().split()
M, N = int(input_data[0]), int(input_data[1])
a, b = int(input_data[M*N+2]) - 1, int(input_data[M*N+3]) - 1
mat = []
idx = 2

for _ in range(M):
    mat.append(input_data[idx:idx+N])
    idx += N
    
for row in mat:
    row[a], row[b] = row[b], row[a]
    print(*row)