import sys

input_data = sys.stdin.read().split()
T = int(input_data[0])
idx = 1

for _ in range(T):
    n = int(input_data[idx])
    day = [int(x) for x in input_data[idx+1:idx+1+n]]
    idx += n + 1
    tong = tong_max = day[0]
    for so in day[1:]:
        tong = max(so, tong + so)
        tong_max = max(tong_max, tong)
    print(tong_max)