import sys

input_data = sys.stdin.read().split()

N = int(input_data[0])
A = [int(x) for x in input_data[1:N+1]]
m =int(input_data[N+1])
A = A[N-m:N+1] + A[:N-m]
print(*A)
