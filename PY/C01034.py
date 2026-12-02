import math
import sys

input_data = sys.stdin.read().split()

if len(input_data) >= 2:
    
    a = int(input_data[0])
    b = int(input_data[1])
    can_a = math.isqrt(a)
    
    bat_dau = can_a if can_a**2==a else can_a + 1
    ket_thuc = math.isqrt(b)
    
    so_luong = max(0, ket_thuc - bat_dau + 1)
    
    print(so_luong)
    
    for i in range(bat_dau, ket_thuc + 1):
        print(i**2)