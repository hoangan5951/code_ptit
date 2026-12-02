import sys

input_data = sys.stdin.read().split()

N = int(input_data[0])

day = [int(x) for x in input_data[1: N+1]]

print(*sorted(day, key = lambda x: (x % 2 == 1, x)))