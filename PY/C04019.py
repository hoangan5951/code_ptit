import sys

input_data = sys.stdin.read().split()

T = int(input_data[0])
idx = 1

for _ in range(T):
    N = int(input_data[idx])
    A = [int(x) for x in input_data[idx+1:idx+N+1]]
    idx += N+1
    thong_ke = {}
    ket_qua = []
    for so in A:
        thong_ke[so] = thong_ke.get(so, 0) + 1
    for so, so_lan in thong_ke.items():
        if so_lan == max(thong_ke.values()):
            ket_qua.append(so)
    print(*ket_qua)