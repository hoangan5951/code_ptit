import sys

input_data = sys.stdin.read().split()

N = int(input_data[0])
a = [int(x) for x in input_data[1 : N + 1]]
A = sorted(set(a))
print(A[-1], A[-2])