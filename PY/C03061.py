import sys


def so_dep(num):
    s = str(num)
    if int(s[0]) * 2 != int(s[-1]) and int(s[-1]) * 2 != int(s[0]):
        return False
    s = s[1:-1]
    return s == s[::-1]

input_data = sys.stdin.read().split()

T = int(input_data[0])

for i in range(T):
    N = int(input_data[i+1])
    if so_dep(N):
        print('YES')
    else:
        print('NO')