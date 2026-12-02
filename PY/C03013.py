import sys


def Fibonacci(n):
    a, b = 0, 1
    so = [0]
    if n <= 0:
        return "Số Fibonacci không xác định cho số âm."
    elif n == 1:
        return so
    for _ in range(2, n + 1):
        so.append(b)
        a, b = b, a + b
    return so

input_data = sys.stdin.read().split()

if input_data:
    n = int(input_data[0])
    print(*Fibonacci(n))