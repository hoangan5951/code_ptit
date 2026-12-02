import sys

input_data = sys.stdin.read().split()

T = int(input_data[0])

for idx in range(1, T + 1):
    N = int(input_data[idx])
    A = [[j + 1 if j <= i else 0 for j in range(N)] for i in range(N)]
    
    print(f"Test {idx}:")
    
    for i in range(N):
        row = [sum(x * y for x, y in zip(A[i], A[j])) for j in range(N)]
        print(*row)
        
    print()