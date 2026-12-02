import sys

input_data = sys.stdin.read().split()

T = int(input_data[0])
idx = 1

for i in range(T):
    N = int(input_data[idx])
    A = [int(x) for x in input_data[idx+1:idx+N+1]]
    B = [int(x) for x in input_data[idx+N+1:idx+N+N+1]]
    idx += N+N+1
    A = sorted(A)
    B = sorted(B, reverse=True)
    C = []
    for j in range(N*2):
        if j % 2 == 0:
            C.append(int(A[j//2]))
        else:
            C.append(int(B[j//2]))
    print(f'Test {i+1}:')
    print(*C)