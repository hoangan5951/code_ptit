cao = int(input())

for i in range(cao):
    ket_qua = ''
    ket_qua += '~'*(cao - i - 1)
    for j in range(i + 1):
        ket_qua += str(2 * j + 1)
    for j in range(i - 1, -1,-1):
        ket_qua += str(2 * j + 1)
    print(ket_qua)