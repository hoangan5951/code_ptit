import sys

input_data = sys.stdin.read().split()

a = int(input_data[0])
tich = []
for i in range(1, 11):
    tich.append(a * i)
print(*tich)