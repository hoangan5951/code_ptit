import sys

input_data = sys.stdin.read().split()

doc = int(input_data[0])
ngang = int(input_data[1])
M = max(doc, ngang)

for i in range(1, doc + 1):
    ket_qua = ''
    gia_tri = M - i + 1
    buoc = -1
    for j in range(ngang):
        ket_qua += str(gia_tri)
        if gia_tri == 1:
            buoc = 1
        gia_tri += buoc
        
    print(ket_qua)