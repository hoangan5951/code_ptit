import sys

input_data = sys.stdin.read().split()

T = int(input_data[0])

for i in range(1, T+1):
    if i < len(input_data):
        a = input_data[i]
        if list(a) == sorted(a):
            print('YES')
        else:
            print('NO')