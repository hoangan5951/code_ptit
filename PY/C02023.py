import sys

input_data = sys.stdin.read().split()

a = int(input_data[0])
b = int(input_data[1])
start = ord('a') + max(a, b) - 1
for i in range(a):
    A = ''.join(chr(start - min(i, j)) for j in range(b))
    print(A)