import sys

input_data = sys.stdin.read().split()

N = int(input_data[0])
A = list(dict.fromkeys([int(x) for x in input_data[1:N+1]]))
print(*A)