import sys

input_data = sys.stdin.read().split()

T = int(input_data[0])
idx = 1
for t in range(1, T + 1):
    N = int(input_data[idx])
    M = int(input_data[idx + 1])
    idx += 2
    A = [[int(x) for x in input_data[idx + r * M : idx + (r + 1) * M]] for r in range(N)]
    
    print(f"Test {t}:")
    
    for r in range(N):
        row = [sum(x * y for x, y in zip(A[r], A[c])) for c in range(N)]
        print(*row)
        
    idx += N*M