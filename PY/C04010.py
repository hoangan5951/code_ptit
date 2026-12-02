import sys

input_data = sys.stdin.read().split()

N = [int(x) for x in input_data[1:]]

danh_sach = sorted(set(N))

print(f'{danh_sach[0]} {danh_sach[1]}')