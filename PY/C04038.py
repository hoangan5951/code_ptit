import sys

input_data = sys.stdin.read().split()
n = int(input_data[0])
day = list(map(int, input_data[1:n+1]))

for i in range(n-1):
    min_idx = i
    for j in range(i+1, n):
        if day[j] < day[min_idx]:
            min_idx = j
    day[i], day[min_idx] = day[min_idx], day[i]
    print(*day)