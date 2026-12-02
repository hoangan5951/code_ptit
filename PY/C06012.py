import sys


def so_dep(num):
    so_nguyen_to = '2357'
    day = str(num)
    dem = 0
    if day != day[::-1]:
        return False
    for so in day:
        if so not in so_nguyen_to:
            dem += 1
    return dem == 0

input_data = sys.stdin.read().split()

T = int(input_data[0])

for i in range(1, T+1):
    N = int(input_data[i])
    if so_dep(N):
        print('YES')
    else:
        print('NO')