import sys


def Fibonacci(n):
    a, b = 1, 1
    if n == 1 or n == 2:
        return 1
    for _ in range(3, n + 1):
        a, b = b, a + b
    return b

input_data = sys.stdin.read().split()

if input_data:
    T = int(input_data[0])
    for i in range(1, T + 1):
        n = int(input_data[i])
        print(Fibonacci(n))