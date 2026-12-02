import sys

input_data = sys.stdin.read().split()

T = int(input_data[0])
idx = 1

for i in range(T):
    N = int(input_data[idx])
    day_so = [int(x) for x in input_data[idx+1:idx+1+N]]
    thong_ke = {}
    print(f"Test {i+1}:")
    for so in day_so:
        thong_ke[so] = thong_ke.get(so, 0) + 1
    for so, so_lan in thong_ke.items():
        print(f"{so} xuat hien {so_lan} lan")
    idx += N + 1