import sys

input_data = list(map(int, sys.stdin.read().split()))
n = input_data[0]
min_a = min(input_data[1:2*n+1:2])
min_b = min(input_data[2:2*n+1:2])
print(min_a * min_b)