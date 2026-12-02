import sys

input_data = sys.stdin.read().split()

T = int(input_data[0])
idx = 1

for _ in range(T):
    a = int(input_data[idx])
    b = int(input_data[idx + 1])
    c = int(input_data[idx + 2])
    d = int(input_data[idx + 3])
    
    dai = abs(c- a)
    rong = abs(d - b)
    if dai == rong:
        print('YES')
    else:
        print('NO')
    
    idx += 4
    