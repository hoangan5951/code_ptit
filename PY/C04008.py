import sys

input_data = sys.stdin.read().split()

T = int(input_data[0])
idx = 1
for i in range(T):
    N = int(input_data[idx])
    M = int(input_data[idx + 1])
    p = int(input_data[idx + 2])
    A = [int(x) for x in input_data[idx + 3:idx+ N + 3]]
    B = [int(y) for y in input_data[idx + N + 3:idx + N + M + 3]]
    
    A = A[:p] + B + A[p:]
    print(f'Test {i+1}:')
    print(*A)
    
    idx += N + M + 3