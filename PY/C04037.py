import sys

input_data = sys.stdin.read().split()

n = int(input_data[0])

A = [int(x) for x in input_data[1:n + 1]]
thong_ke = {}
ket_qua = []

for so in A:
    thong_ke[so] = thong_ke.get(so, 0) + 1
for so, so_lan in thong_ke.items():
    if so_lan > 1:
        ket_qua.append(so)

print(len(ket_qua))
print(*ket_qua)