import sys

input_data = sys.stdin.read().split()

if input_data:
    
    n = int(input_data[0])
    day_so = [int(x) for x in input_data[1:n+1]]
    tong = sum(day_so)
    trung_binh = tong / n
    
    print(f"{trung_binh:.3f}")