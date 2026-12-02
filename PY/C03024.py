import sys

input_data = sys.stdin.read().split()

def tinh_tong_chu_so(num):
    tong = 0
    for digit in str(num):
        tong += int(digit)
    return tong

a = int(input_data[0])
b = int(input_data[1])

if tinh_tong_chu_so(a) < tinh_tong_chu_so(b) or tinh_tong_chu_so(a) == tinh_tong_chu_so(b):
    print(a, b)
else:
    print(b, a)