import sys

input_data = [line.strip() for line in sys.stdin if line.strip()]
M, N = map(int, input_data[0].split())
a, b = map(int, input_data[M+1].split())
input_data[a], input_data[b] = input_data[b], input_data[a]
for i in range(1, M+1):
    print(input_data[i])