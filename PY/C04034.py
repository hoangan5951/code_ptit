import sys

input_data = sys.stdin.read().split()

if input_data:
    T = int(input_data[0])
    i = 1
    for _ in range(T):
        if i < len(input_data):
            n = int(input_data[i])
            i += 1
            day_so = [int(x) for x in input_data[i:i+n]]
            i += n
            ket_qua = []
            max = -1
            
            for k in range(n-1, -1,-1):
                if day_so[k] > max:
                    ket_qua.append(day_so[k])
                    max = day_so[k]
            
            # Sắp xếp lại danh sách ket_qua
            ket_qua.sort(reverse=True)
            print(*ket_qua)