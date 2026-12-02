import sys

input_data = sys.stdin.read().split()

cao = int(input_data[0])
chan = [2, 4, 6, 8, 10, 12, 14, 16, 18, 20]
le = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]

for i in range(cao):
    ket_qua = ''
    for j in range(i + 1):
        if i % 2 == 0:
            ket_qua += str(le[j])
        else:
            ket_qua += str(chan[j])
    print(ket_qua)