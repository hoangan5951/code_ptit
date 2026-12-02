import sys

input_data = sys.stdin.read().split()

N = int(input_data[0])
A = [int(x) for x in input_data[1:N+1]]
B=[]
for i in range(N):
    B = A[:i+1]
    print(f'Buoc {i }:', *sorted(B))