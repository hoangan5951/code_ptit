import sys

input_data = sys.stdin.read().split()

N = int(input_data[0])
A = [int(x) for x in input_data[1:N+1]]
for i in range(N-1):
    for j in range(i+1, N):
        if A[j] < A[i]:
            A[i], A[j] = A[j], A[i]
    print(f'Buoc {i + 1}:', *A)