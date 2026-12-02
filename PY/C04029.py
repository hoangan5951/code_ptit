import sys

input_data = sys.stdin.read().split()

N = int(input_data[0])
A = [int(x) for x in input_data[1:N+1]]
buoc = 1

for i in range(N):
    hoan_doi = False
    for j in range(N-1-i):
        if A[j] > A[j+1]:
            A[j], A[j+1] = A[j+1], A[j]
            hoan_doi = True
    if hoan_doi:
        print(f'Buoc {buoc}:', *A)
        buoc += 1
    else:
        break