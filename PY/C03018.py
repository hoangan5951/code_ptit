import sys


def so_nguyen_to(num):
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True

def so_Fibonacci(num):
    Fibonacci = [0, 1, 2, 3, 5, 8, 13, 21]
    tong = 0
    for k in str(num):
        tong += int(k)
    return tong in Fibonacci

input_data = sys.stdin.read().split()

a = int(input_data[0])
b = int(input_data[1])

if a > b:
    a, b = b, a

so = []

for i in range(a, b + 1):
    if so_Fibonacci(i) and so_nguyen_to(i):
        so.append(i)
        
print(*so)