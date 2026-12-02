import sys

input_data = sys.stdin.read().split()

N = int(input_data[0])

def diem_trung_tam(N):
    day_so = [int(x) for x in input_data[1:N*2-1]]

    thong_ke = {}

    for so in day_so:
        thong_ke[so] = thong_ke.get(so, 0) + 1
    for so_lan in thong_ke.values():
        if so_lan == N-1:
            print('Yes')
            return
    print('No')

diem_trung_tam(N)