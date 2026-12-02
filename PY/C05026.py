import math
import sys


def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(math.sqrt(num)) + 1):
        if num % i == 0:
            return False
    return True

input_data = list(map(int, sys.stdin.read().split()))
n = int(input_data[0])
primes_row = []
for i in range(n):
    row = input_data[1+i*n:1+(i+1)*n]
    primes_row.append([x for x in row if is_prime(x)])
max_primes_row = max(range(n), key=lambda i: len(primes_row[i]))

print(max_primes_row + 1)
print(*primes_row[max_primes_row])