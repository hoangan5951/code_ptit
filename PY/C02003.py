import sys

input_data = sys.stdin.read().split()

canh = int(input_data[0])

for i in range(canh):
    if i == 0 or i == canh - 1:
        print('*' * canh)
    else:
        print('*' + '.' * (canh - 2) + '*') 