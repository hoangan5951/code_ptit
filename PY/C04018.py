import sys

input_data = sys.stdin.read().split()

T = int(input_data[0])
idx = 1

for _ in range(T):
    N = int(input_data[idx])
    A = [int(x) for x in input_data[idx+1:idx+N+1]]
    idx += N+1
    dem = 0
    for i in range(len(A)-1):
        if int(A[i]) == int(A[i+1]):
            dem += 1
    print(dem)