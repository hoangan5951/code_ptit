import sys

input_data = sys.stdin.read().split()

ket_qua = []

for i in input_data:
    if i not in ket_qua:
        ket_qua.append(i)

print(*ket_qua)