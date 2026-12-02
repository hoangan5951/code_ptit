import sys

input_data = sys.stdin.read().split()

N = int(input_data[0])
idx = 1
chan = [int(x) for x in input_data[idx:N+1] if int(x) % 2 == 0]
le = [int(x) for x in input_data[idx:N+1] if int(x) % 2 == 1]
print(*chan)
print(*le)