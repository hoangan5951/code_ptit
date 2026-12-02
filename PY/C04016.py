import sys


def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

input_data = sys.stdin.read().split()

T = int(input_data[0])
idx = 1
for i in range(T):
    N = int(input_data[idx])
    day_so = [int(x) for x in input_data[idx+1:idx+1+N]]
    so_nguyen_to = sorted([so for so in day_so if is_prime(so)])
    thong_ke = {}
    for so in so_nguyen_to:
        thong_ke[so] = thong_ke.get(so, 0) + 1
    print(f"Test {i+1}:")
    for so, so_lan in thong_ke.items():
        print(f"{so} xuat hien {so_lan} lan")
    idx += N + 1