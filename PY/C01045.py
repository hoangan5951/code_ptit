import sys

input_data = sys.stdin.read().split()

N = input_data[0]
ket_qua = N[0] + N[-1]
print(*ket_qua)