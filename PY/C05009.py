import sys

input_data = sys.stdin.read().split()
m = int(input_data[0])
matrix = []
idx = 1

for _ in range(m):
    matrix.append(input_data[idx:idx+m])
    idx += m

for i in range(m):
    matrix[i][i], matrix[i][m-1-i] = matrix[i][m-1-i], matrix[i][i]
    print(*matrix[i])