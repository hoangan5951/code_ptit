import sys

input_data = sys.stdin.read().split()

rong = int(input_data[0])
cao = int(input_data[1])

for i in range(cao):
    if i == 0 or i == cao - 1:
        print('*' * rong)
    else:
        if rong == 1:
            print('*')
        else:
            print('*' + ' ' * (rong -2) + '*')