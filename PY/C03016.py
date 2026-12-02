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
    T = int(input_data[0])
    for i in range(1,T+1):
        n = int(input_data[i])
        if Fibonacci(n):
            print('YES')
        else:
            print('NO')