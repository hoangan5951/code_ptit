import sys

input_data = sys.stdin.read().split()

n = int(input_data[0])
digits = [int(d) for d in str(n)]
print(sum(digits))