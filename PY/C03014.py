import math
import sys

input_data = sys.stdin.read().split()


if input_data:
    T= int(input_data[0])
    i = 1
    for _ in range(T):
        if i + 1 < len(input_data):
            a = int(input_data[i])
            b = int(input_data[i+1])
            
            print(math.lcm(a,b), math.gcd(a,b))
            i += 2