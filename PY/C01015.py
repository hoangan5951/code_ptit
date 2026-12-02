import math
import sys

input_data = sys.stdin.read().split()

a = int(input_data[0])
b = int(input_data[1])
c = int(input_data[2])
delta = b**2 - 4*a*c
if delta < 0:
    print("NO")
elif delta == 0:
    x = -b / (2*a)
    print(f"{x:.2f}")
else:
    x1 = (-b + math.sqrt(delta)) / (2*a)
    x2 = (-b - math.sqrt(delta)) / (2*a)
    print(f"{x1:.2f} {x2:.2f}")