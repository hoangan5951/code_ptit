import sys


def phan_tich(n):
    tong = 0
    i = 2
    while i*i <= n:
        while n % i == 0:
            tong += sum(int(chu_so) for chu_so in str(i))
            n //= i
        i += 1
    if n > 1:
        tong += sum(int(chu_so) for chu_so in str(n))
    return tong

input_data = sys.stdin.read().split()

if input_data:
    n = int(input_data[0])
    a = sum([int(so) for so in str(n)])
    b = phan_tich(n)
    if a == b:
        print("YES")
    else:
        print("NO")