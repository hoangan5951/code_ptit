import sys


def so_dep(num):
    day = str(num)
    tong = sum(int(x) for x in day)
    if day[0] != day[-1] != 8:
        return False
    if tong % 10 != 0:
        return False
    return day == day[::-1]

input_data = sys.stdin.read().split()

T = int(input_data[0])

for i in range(1, T+1):
    N = int(input_data[i])
    if so_dep(N):
        print('YES')
    else:
        print('NO')