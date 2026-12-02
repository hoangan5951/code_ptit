import sys

input_data = sys.stdin.read().split()

cao = int(input_data[0])

for i in range(cao):
    ket_qua = ''
    for j in range(i + 1 + i):
        ket_qua += str(j+1)
    print(ket_qua)