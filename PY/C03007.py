import sys


def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True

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
    so = []
    if idx + 1 < len(input_data):
        a = int(input_data[idx])
        b = int(input_data[idx + 1])
        if a > b:
            a, b = b, a
        for j in range(a, b + 1):
            if is_prime(j) and thuan_nghich(j):
                so.append(j)
        for k in range(0, len(so), 10):
            print(*so[k:k + 10])
        idx += 2