import sys

input_data = sys.stdin.read().split()

T = int(input_data[0])
idx = 1
for _ in range(T):
    n = int(input_data[idx])
    so_chan = 0
    chan = [0, 2, 4, 6, 8]
    for so in str(n):
        if int(so) in chan:
            so_chan += 1
    if so_chan >= (len(str(n)) // 2) + 1 and n % 2 == 0:
        print("YES")
    else:
        print("NO")
    idx += 1