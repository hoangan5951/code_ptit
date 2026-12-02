import sys

input_data = sys.stdin.read().split()

a = int(input_data[0])
b = int(input_data[1])
base = ''.join(chr(ord('A') + i) for i in range(b))
for i in range(a):
    k = min(i, b - 1)
    print(base[k:] + base[:k][::-1])