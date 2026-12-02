import sys

input_data = sys.stdin.read().split()

T = int(input_data[0])
A = [int(x) for x in input_data[1:T+1]]
print(*sorted(A))