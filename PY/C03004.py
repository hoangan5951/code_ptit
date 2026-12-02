import math
import sys

input_data = sys.stdin.read().split()

if input_data:
    a = int(input_data[0])
    b = int(input_data[1])
    print(math.gcd(a,b))
    print(math.lcm(a,b))