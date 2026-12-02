import sys

input_data = sys.stdin.read().split()

    
for i in range(1, len(input_data)):
    so = input_data[i]

    if so[0] == so[-1]:
        print("YES")
    else:
        print("NO")