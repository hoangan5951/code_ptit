import sys

input_data = sys.stdin.read().split()

N = input_data[0]
so_nguyen_to = [2, 3, 5, 7]
day = []
thong_ke = {}

for so in str(N):
    if int(so) in so_nguyen_to:
        day.append(so)
for so in day:
    thong_ke[so] = thong_ke.get(so, 0) + 1
for so, so_lan in thong_ke.items():
    print(f'{so} {so_lan}')