import math
import sys


def is_prime(num):
    if x < 2:
        return False
    for d in range(2, math.isqrt(x) + 1):
        if x % d == 0:
            return False
    return True

input_data = list(map(int, sys.stdin.read().split()))
n = input_data[0]
matrix = [input_data[1+i*n:1+(i+1)*n] for i in range(n)]
tong = 0

for i in range(n):
    for x in matrix[i][i:]:
        if is_prime(x):
            tong += x
print(tong)