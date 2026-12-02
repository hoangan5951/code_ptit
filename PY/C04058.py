import sys


def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True

input_data = sys.stdin.read().split()

T = int(input_data[0])
idx = 1

for _ in range(T):
    N = int(input_data[idx])
    A = [int(x) for x in input_data[idx+1:idx+1+N]]
    so_nguyen_to = [int(x) for x in A if is_prime(x)]
    print(*sorted(set(so_nguyen_to)))
    idx += N+1