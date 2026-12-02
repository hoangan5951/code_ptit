import math
import sys

input_data = sys.stdin.read().split()

if len(input_data) >= 2:
    
    a = int(input_data[0])
    b = int(input_data[1])
    
    if math.factorial(a) % 2**b == 0:
        print("Yes")
    else:
        print("No")