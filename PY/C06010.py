import sys


def thuan_nghich(num):
    N = str(num)
    return int(N[::-1]) == num
    
input_data = sys.stdin.read().split()

T = int(input_data[0])

for i in range(1, T + 1):
    n = int(input_data[i])
    day = []
    for so in str(n):
        if int(so) % 2 == 0:
            day.append(so)
    if len(day) == len(str(n)) and thuan_nghich(n):
        print('YES')
    else:
        print('NO')