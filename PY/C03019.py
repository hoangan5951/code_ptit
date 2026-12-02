import sys

input_data = sys.stdin.read().split()

T = int(input_data[0])

for i in range(1, T+1):
    N = int(input_data[i])
    if N == 1:
        print(0)
    elif N == 2:
        print(1)
    elif N % 2 == 0:
        print(18*(10**((N-4)//2)))
    else:
        print(9*10**((N-3)//2))