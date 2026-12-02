import sys


def so_nguyen_to(num):
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True
    
input_data = sys.stdin.read().split()


    
for i in range(1, len(input_data)):
    n = int(input_data[i])
    
    if so_nguyen_to(n):
        print("YES")
    else:
        print("NO")