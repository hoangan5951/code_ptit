import sys

input_data = sys.stdin.read().split()

canh = int(input_data[0])


for i in range((-(canh-1)), canh):
    ket_qua = ''
    for j in range((-(canh-1)), canh):
        gia_tri = max(abs(i), abs(j)) + 1
        ket_qua += str(gia_tri)
        
    print(ket_qua)