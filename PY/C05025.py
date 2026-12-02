import sys

input_data = sys.stdin.read().split()
T = int(input_data[0])
idx = 1

for t in range(1, T + 1):
    n, m = int(input_data[idx]), int(input_data[idx+1])
    idx += 2
    mat = [list(map(int, input_data[idx+i*m:idx+(i+1)*m])) for i in range(n)]
    idx += n * m

    for i in range(n):
        for j in range(m):
            for k in range(i, n):
                for l in range(j, m):
                    if mat[i][j] > mat[k][l]:
                        mat[i][j], mat[k][l] = mat[k][l], mat[i][j]

    print(f"Test {t}:")
    for row in mat:
        print(*row)