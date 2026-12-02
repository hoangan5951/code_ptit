import sys

input_data = sys.stdin.read().split()

T = int(input_data[0])

for i in range(1, T+1):
    N = input_data[i]
    if not N.isdigit() or N[0] == '0':
        print('INVALID')
    elif len(set(N)) == 10:
        print('YES')
    else:
        print('NO')