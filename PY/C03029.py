import sys

input_data = sys.stdin.read().split()

T = int(input_data[0])

for i in range(1, T + 1):
    N = input_data[i]
    dem = 0
    for so in N:
        if int(so) % 2 == 0:
            dem += 1
    if dem == len(N):
        print('YES')
    else:
        print('NO')