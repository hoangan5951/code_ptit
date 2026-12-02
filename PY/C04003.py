import sys

input_data = sys.stdin.read().split()

T = int(input_data[0])

idx = 1

for i in range(T):
    n = int(input_data[idx])
    day = [int(x) for x in input_data[idx+1:idx+n+1]]
    if day == day[::-1]:
        print('YES')
    else:
        print('NO')
    idx += n + 1