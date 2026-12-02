import math
import sys

input_data = sys.stdin.read().split()

for i in range(0, len(input_data), 2):
    start = int(input_data[i])
    end = int(input_data[i+1])
    
    d = abs(end - start)
    k = math.isqrt(d)
    if d == 0:
        print(0)
    elif d == k**2:
        print(2 * k - 1)
    elif k**2 < d <= k**2 + k:
        print(2 * k)
    elif d > k**2 + k:
        print(2 * k + 1)