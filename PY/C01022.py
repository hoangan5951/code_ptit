import sys

input_data = sys.stdin.read().split()

for i in range(1, len(input_data)):
    N = int(input_data[i])
    digits = [int(d) for d in str(N)]
    print(sum(digits))