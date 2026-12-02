import sys

input_data = sys.stdin.read().split()
for i in range(1, int(input_data[0]) + 1):
    n = input_data[i]
    if set(n) <= {'0', '1', '8', '9'}:
        print(int(n.replace('8','0').replace('9','0')) if int(n.replace('8','0').replace('9','0')) != 0 else 'INVALID')
    else:
        print('INVALID')