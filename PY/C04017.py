import sys


def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True

input_data = sys.stdin.read().split()

n = int(input_data[0])
so_nguyen_to = []

for i in range(1, n+1):
    a = int(input_data[i])    
    if is_prime(a):
        so_nguyen_to.append(a)
print(len(so_nguyen_to), *so_nguyen_to)