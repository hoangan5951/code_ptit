import sys

input_data = sys.stdin.read().split()   

for i in range(1, len(input_data)):
    
    N = int(input_data[i])
    
    print(N ** 2)