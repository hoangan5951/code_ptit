import sys

input_data = sys.stdin.read().split()

T = int(input_data[0])
mang = []

for i in range(1, T+1):
    mang.append(input_data[i])
print(*mang[::-1])