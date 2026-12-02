import sys


def Fibonacci(n):
    if n < 0:
        return False    
    a, b = 0, 1
    while a < n:
        a, b = b, a + b       
    return a == n

input_data = sys.stdin.read().split()

if input_data:
    n = int(input_data[0])
    if Fibonacci(n):
        print(1)
    else:
        print(0)