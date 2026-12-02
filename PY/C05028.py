import sys

input_data = sys.stdin.read().split()
n = int(input_data[0])
bang = [[int(ch) for ch in row] for row in input_data[1:1+n]]
buoc = 0

for r in range(n-1, -1, -1):
    for c in range(n - 1, -1, -1):
        if bang[r][c] == 1:
            buoc += 1
            for i in range(r + 1):
                for j in range(c + 1):
                    bang[i][j] ^= 1
print(buoc)