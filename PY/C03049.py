import sys

input_data = sys.stdin.read().split()

T = int(input_data[0])
idx = 1
for _ in range(T):
    n = int(input_data[idx])
    so_le = 0
    le = [1, 3, 5, 7, 9]
    for so in str(n):
        if int(so) in le:
            so_le += 1
    if so_le >= (len(str(n)) // 2) + 1 and n % 2 == 1:
        print("YES")
    else:
        print("NO")
    idx += 1