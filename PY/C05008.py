import sys

input_data = sys.stdin.read().split()
T = int(input_data[0])
idx = 1

for t in range(T):
    hang, cot = int(input_data[idx]), int(input_data[idx+1])
    idx += 2
    matrix = []
    for _ in range(hang):
        matrix.append(list(map(int, input_data[idx:idx+cot])))
        idx += cot
    max_hang = max(range(hang), key=lambda i: sum(matrix[i]))
    matrix.pop(max_hang)
    tong_cot = [sum(c) for c in zip(*matrix)]
    max_cot = tong_cot.index(max(tong_cot))
    
    print(f'Test {t+1}:')
    for row in matrix:
        print(*(row[:max_cot] + row[max_cot+1:]))