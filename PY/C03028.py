import sys


def gia_tri(n, k):
    if k == 0 or k == n:
        return 1
    return gia_tri(n - 1, k - 1) + gia_tri(n - 1, k)

input_data = sys.stdin.read().split()

N = int(input_data[0])

for i in range(N):
    day = []
    for j in range(i+1):
        day.append(gia_tri(i,j))
    print(*day)