import sys

input_data = sys.stdin.read().split()

T = int(input_data[0])
for i in range(1,T+1):
    n = int(input_data[i])
    digits = [int(d) for d in str(n)]
    if sum(digits) % 10 == 0:
        print('YES')
    else:
        print('NO')