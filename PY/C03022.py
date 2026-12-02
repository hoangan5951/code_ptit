import sys


def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True

input_data = sys.stdin.read().split()

N = int(input_data[0])
so = []

for i in range(2, N + 1):
    if is_prime(i):
        tong = 0
        for digit in str(i):
            tong += int(digit)
        if tong % 5 == 0:
            so.append(i)

print(*so)
print(len(so))