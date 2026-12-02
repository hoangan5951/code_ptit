import sys

input_data = sys.stdin.read().split()

T = int(input_data[0])
idx = 1
for i in range(T):
    a = abs(int(input_data[idx]) - int(input_data[idx + 1]))
    idx += 2
    print(a)