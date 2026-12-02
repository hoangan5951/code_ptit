n = int(input())
Fibonacci = [0, 1]
while len(Fibonacci) < n * n:
    Fibonacci.append(Fibonacci[-1] + Fibonacci[-2])

dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]
matrix = [[-1] * n for _ in range(n)]
r, c, huong = 0, 0, 0
    
for val in Fibonacci[:n*n]:
    matrix[r][c] = val
    nr, nc = r + dirs[huong][0], c + dirs[huong][1]
        
    if not (0 <= nr < n and 0 <= nc < n and matrix[nr][nc] == -1):
        huong = (huong + 1) % 4
        nr, nc = r + dirs[huong][0], c + dirs[huong][1]
    r, c = nr, nc
    
for row in matrix:
    print(*row)