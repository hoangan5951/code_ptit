import math
import sys

input_data = sys.stdin.read().split()

a = int(input_data[0])
b = int(input_data[1])

if a > b:
    a, b = b, a

for i in range(a, b):
    for j in range(i+1, b + 1):
        if math.gcd(i, j) == 1:
            print(f'({i},{j})')