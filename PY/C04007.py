import sys

input_data = sys.stdin.read().split()

a = int(input_data[0])
A = [int(x) for x in input_data[2: a + 2]]
b = int(input_data[1])
B = [int(y) for y in input_data[a + 2:a + b + 2]]
vi_tri = int(input_data[2 + a + b])

A = A[:vi_tri] + B + A[vi_tri:]

print(*A)