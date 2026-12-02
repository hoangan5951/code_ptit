import sys

input_data = sys.stdin.read().split()

a = min(int(x) for x in input_data)
print(a)
