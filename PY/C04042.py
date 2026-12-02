import sys
from collections import Counter

input_data = sys.stdin.read().split()
T = int(input_data[0])
idx = 1

for _ in range(T):
    n = int(input_data[idx])
    day = list(map(int, input_data[idx+1:idx+n+1]))
    idx += n + 1
    dem = Counter(day)
    for x in day:
        if dem[x] > 1:
            print(x)
            break
    else:
            print('NO')