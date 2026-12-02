import sys

input_data = sys.stdin.read().split()

doc = int(input_data[0])
ngang = int(input_data[1])

for i in range(1, doc + 1):
    ket_qua = ''
    if i <= ngang:
        for j in range(i, ngang + 1):
            ket_qua += str(j)
        for j in range(1, i):
            ket_qua += str(ngang-j)
    else:
        ket_qua += str(i)
        for j in range(1, ngang):
            ket_qua += str(i - j)
    print(ket_qua)