import math
import sys

input_data = sys.stdin.read().split()

T  = int(input_data[0])
idx = 1
for _ in range(T):
    a = int(input_data[idx])
    b = int(input_data[idx+1])
    c = int(input_data[idx+2])
    d = int(input_data[idx+3])
    idx += 4
    if math.gcd(a,b) == math.gcd(c,d):
        print('YES')
    else:
        print('NO')