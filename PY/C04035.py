import sys

input_data = sys.stdin.read().split()
T = int(input_data[0])
idx = 1
nhom_1 = []
nhom_2 = []

for _ in range(T):
    u, d = int(input_data[idx]), int(input_data[idx + 1])
    idx += 2
    if u > d:
        nhom_1.append((u, d))
    else:
        nhom_2.append((u, d))
        
nhom_1.sort(key=lambda x: x[0])
nhom_2.sort(key=lambda x: x[1], reverse=True)

up = down = 0
for u, d in nhom_1 + nhom_2:
    up += u
    down = max(down, up) + d
print(down)