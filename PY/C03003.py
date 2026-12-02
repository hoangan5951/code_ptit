import sys

input_data = sys.stdin.read().split()
N = int(input_data[0])

LIMIT = 1300000

# Khởi tạo: ban đầu coi tất cả đều là số nguyên tố
is_prime = [True] * LIMIT

# 0 và 1 không phải số nguyên tố
is_prime[0] = False
is_prime[1] = False

# Sàng Eratosthenes
i = 2

while i * i < LIMIT:
    if is_prime[i]:
        j = i * i

        while j < LIMIT:
            is_prime[j] = False
            j += i

    i += 1

# In N số nguyên tố đầu tiên
count = 0

for i in range(2, LIMIT):
    if is_prime[i]:
        print(i)
        count += 1

        if count == N:
            break