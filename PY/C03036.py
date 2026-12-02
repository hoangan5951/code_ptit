import sys


def thuan_nghich(num):
    N = str(num)
    if len(N) == 1:
        ket_qua = int(N)
    else:
        n = N[::-1]
        ket_qua = int(n)
    return num == ket_qua

input_data = sys.stdin.read().split()

T = int(input_data[0])
idx = 1

for _ in range(T):
    n = int(input_data[idx])
    le = [1, 3, 5, 7, 9]
    tong = 0
    for so in str(n):
        if int(so) in le:
            tong += int(so)
        else:
            tong += 163
    if tong < 163 and tong % 2 !=0 and thuan_nghich(n):
        print("YES")
    else:
        print("NO")
    idx += 1