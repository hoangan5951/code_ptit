import sys

input_data = sys.stdin.read().split()

cao = int(input_data[0])

for i in range(cao):
    if i == 0 or i == cao - 1 or i == 1:
        print('*' * (i + 1))
    else:
        print('*' + '.' * (i-1) + '*')