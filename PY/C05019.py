import sys

LIMIT = 3000
so_nguyen_to = [True] * LIMIT
primes = []
for i in range(2, LIMIT):
    if so_nguyen_to[i]:
        primes.append(i)
        for j in range(i * i, LIMIT, i):
            so_nguyen_to[j] = False

input_data = sys.stdin.read().split()
T = int(input_data[0])
dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]

for t in range(1, T + 1):
    n = int(input_data[t])
    matrix = [[0] * n for _ in range(n)]
    r, c = 0, 0
    huong = 0
    
    for val in primes[:n*n]:
        matrix[r][c] = val
        nr, nc = r + dirs[huong][0], c + dirs[huong][1]
        
        if not (0 <= nr < n and 0 <= nc < n and matrix[nr][nc] == 0):
            huong = (huong + 1) % 4
            nr, nc = r + dirs[huong][0], c + dirs[huong][1]
            
        r, c = nr, nc
    w = len(str(primes[n*n - 1]))
    print(f'Test {t}:')
    for row in matrix:
        print(*(f'{x:>{w}}' for x in row))