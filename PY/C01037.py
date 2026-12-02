import sys

input_data = sys.stdin.read().split()

if input_data:
    a = int(input_data[0])
    b = int(input_data[1])
    bat_dau = min(a,b)
    ket_thuc = max(a,b)
    tong = 0
    for i in range(bat_dau, ket_thuc + 1):
        tong += i
    print(tong)