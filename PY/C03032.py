import sys


def is_prime(num):
    so_nguyen_to = [2, 3, 5, 7]
    for so in str(num):
        if int(so) not in so_nguyen_to:
            return False
    for j in range(2,int(num**0.5) + 1):
        if num % j == 0:
            return False
    return True
          

input_data = sys.stdin.read().split()

T = int(input_data[0])
idx =1

for k in range(T):
    a = int(input_data[idx])
    b = int(input_data[idx+1])
    dem = 0
    for i in range(min(a,b),max(a,b) + 1):
        if is_prime(i):
            dem += 1
    print(dem)
    idx += 2