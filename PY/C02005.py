import sys

input_data = sys.stdin.read().split()

hang = int(input_data[0])
cot = int(input_data[1])

for i in range(hang):
    print('~' * (i) + '*' * cot)