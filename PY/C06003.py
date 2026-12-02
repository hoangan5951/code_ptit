import sys

input_data = sys.stdin.read().splitlines()
T = int(input_data[0].strip())
    
for i in range(1, T + 1):
    if i < len(input_data):
        print(len(input_data[i].split()))