N = int(input())
matrix = [[0] * N for _ in range(N)]

r = c = 0
dr, dc = 0, 1

for gia_tri in range(1, N * N + 1):
    matrix[r][c] = gia_tri
    if not (0 <= r + dr < N and 0 <= c + dc < N and matrix[r + dr][c + dc] == 0):
        dr, dc = dc, -dr
    r += dr
    c += dc

for row in matrix:
    print(*row)