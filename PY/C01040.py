import sys

input_data = sys.stdin.read().split()

if input_data:
    N = int(input_data[0])
    tong = 0
    for i in range(1,N//2+1):
        if N % i == 0:
            tong += i
    if tong == N:
        print(1)
    else:
        print(0)