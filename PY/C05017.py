import sys

input_data = sys.stdin.read().split()
T = int(input_data[0])
idx = 1

for _ in range(T):
    n, m = int(input_data[idx]), int(input_data[idx + 1])
    idx += 2
    
    matrix = [input_data[idx+i*m:idx+(i+1)*m] for i in range(n)]
    idx += n * m
    ket_qua = []
    
    while matrix:
        ket_qua.extend(matrix.pop(0))
        matrix = list(zip(*matrix))[::-1]
        
    print(*ket_qua)