import sys

input_data = sys.stdin.read().split()
B = []
for i in range(len(input_data)-1):
    A = input_data[i]
    B.append(A[0].lower())
B.append(input_data[-1].lower())
print(''.join(B) + '@ptit.edu.vn')
