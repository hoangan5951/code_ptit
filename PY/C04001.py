import sys

input_data = sys.stdin.read().split()

if input_data:
    
    # Lấy số lượng bộ test
    T = int(input_data[0])
    i = 1
    
    for _ in range(T):
        
        if i < len(input_data):
            
            # Lấy số lượng phần tử
            n = int(input_data[i])
            i += 1
            
            # Cắt chuỗi số
            day_so = input_data[i:i+n]
            
            # Lọc số chẵn
            ket_qua = [so for so in day_so if int(so) % 2 == 0]
            
            print(" ".join(ket_qua))
            
            i += n