import sys

input_data = sys.stdin.read().split()

N = int(input_data[0])

day = [int(x) for x in input_data[1:N+1]]

for i in range(N-1):
    idx = i
    for j in range(i+1, N):
        if day[j] < day[idx]:
            idx = j
    day[i], day[idx] = day[idx], day[i]
    print(f'Buoc {i + 1}:', *day)