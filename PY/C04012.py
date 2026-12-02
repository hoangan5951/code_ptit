import sys

input_data = sys.stdin.read().split()

N = int(input_data[0])
thong_ke = {}
so_xuat_hien_nhieu = []
n = [int(x) for x in input_data[1:N+1]]

for so in n:
    thong_ke[so] = thong_ke.get(so, 0) + 1
for so, so_lan in thong_ke.items():
    if so_lan > 1:
        so_xuat_hien_nhieu.append(so)

print(*so_xuat_hien_nhieu)