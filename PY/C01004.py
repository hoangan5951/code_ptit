import sys

input_data = sys.stdin.read().split()

for i in range(1, len(input_data)):
    
    N = int(input_data[i])
    ketqua = 1/N
    
    print(f"{ketqua:.15f}")