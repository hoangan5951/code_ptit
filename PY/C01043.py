import math
import sys

input_data = sys.stdin.read().split()


N = int(input_data[0])
tong = 0
for so in str(N):
    tong += math.factorial(int(so))
if tong == N:
    print(1)
else:
    print(0)