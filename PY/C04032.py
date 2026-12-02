import sys

input_data = sys.stdin.read().split()

thong_ke = {}
day = []
for i in range(len(input_data)):
    if i < len(input_data):
        a = input_data[i]
        if list(a) == sorted(a):
            day.append(a)

for so in sorted(day):
    thong_ke[so] = thong_ke.get(so, 0) + 1
thong_ke = sorted(thong_ke.items(), key=lambda x: x[1], reverse=True)
for so, so_lan in thong_ke:
    print(f'{so} {so_lan}')