import sys

input_data = sys.stdin.read().split()

T = int(input_data[0])
idx = 1

for _ in range(T):
    n = int(input_data[idx])
    a = list(map(int, input_data[idx+1:idx+1+n]))
    idx += n + 1
    a.sort()
    diff = [a[i] - a[i-1] for i in range(1, n)]
    C = min(diff)
    D = diff.count(C)
    print(f'{C} {D}')