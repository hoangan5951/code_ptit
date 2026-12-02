import sys


def phan_tich(n):
    thua_so = []
    i = 2
    while i*i <= n:
        if n % i == 0:
            thua_so.append(i)
            n //= i
        else:
            i += 1
    if n > 1:
        thua_so.append(n)
    return thua_so

input_data = sys.stdin.read().split()

n = int(input_data[0])
ket_qua = phan_tich(n)
print("x".join(map(str, ket_qua)))