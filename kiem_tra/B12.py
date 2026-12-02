import sys

input_data = sys.stdin.read().split()

T = int(input_data[0])
idx = 1

for _ in range(T):
    N = int(input_data[idx])
    A = [int(x) for x in input_data[idx+1:idx+1+N]]
    if A == A[::-1]:
        print("YES")
    else:
        print("NO")
    idx += N+1