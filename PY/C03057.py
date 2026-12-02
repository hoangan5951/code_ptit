import sys

input_data = sys.stdin.read().split()

T = int(input_data[0])
idx = 1

for i in range(T):
    a = int(input_data[idx])
    b = int(input_data[idx+1])
    idx += 2
    print(int(str(a).replace('6','5')) + int(str(b).replace('6','5')),int(str(a).replace('5','6')) + int(str(b).replace('5','6')))