import sys

input_data = sys.stdin.read().splitlines()
input_data = [line.strip() for line in input_data if line.strip()]

if len(input_data) >= 2:
    s1 = input_data[0]
    s2 = input_data[1]
    danh_sach = s1.split()
    
    ket_qua = [tu for tu in danh_sach if tu != s2]
    
    print(" ".join(ket_qua))