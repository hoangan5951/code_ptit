import sys

input_data = sys.stdin.read().split()

T = int(input_data[0])
idx = 1

for k in range(T):
    hang = int(input_data[idx])
    cot = int(input_data[idx+1])
    vi_tri = idx + 2
    
    print(f'Test {k+1}:')

    for i in range(hang):        
        matrix = []
        for j in range(cot):
            if j != 0:
                matrix.append(int(input_data[vi_tri]))
            vi_tri += 1
        if i != 0:
            print(*matrix)
    idx += cot * hang + 2