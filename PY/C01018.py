import math
import sys


def so_chinh_phuong(n):
    if n < 0:
        return False
    chinh_phuong = int(math.sqrt(n))
    return chinh_phuong ** 2 == n

input_data = sys.stdin.read().split()

for i in range(1, len(input_data)):
    N = int(input_data[i])
    if so_chinh_phuong(N):
        print("YES")
    else:
        print("NO")