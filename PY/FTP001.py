N = int(input())
for i in range(1, N + 1):
    row = [0] * (i - 1) + [j for j in range(N - i + 1)]
    print(*row)