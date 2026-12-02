import sys

input_data = sys.stdin.read().split()
a, b = int(input_data[0]), int(input_data[1])

for i in range(a):
    print("".join(chr(ord("A") + min(a - 1 - i + j, b - 1)) for j in range(b)))