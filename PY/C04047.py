import sys

input_data = sys.stdin.read().split()
N = int(input_data[0])
idx = 1
nhom = []
for _ in range(N):
    den, check_in = int(input_data[idx]), int(input_data[idx+1])
    idx += 2
    nhom.append((den, check_in))

nhom.sort(key=lambda x: x[0])
time = 0

for den, check_in in nhom:
    time = max(time, den) + check_in
    
print(time)