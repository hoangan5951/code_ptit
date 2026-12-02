import sys

input_data = sys.stdin.read().split()

n = int(input_data[0])
m = int(input_data[1])

A = [int(x) for x in input_data[2:n+2]]
B = [int(x) for x in input_data[n+2:m+n+2]]

a = set(A)
b = set(B)

A_B = [int(x) for x in a if x not in b]
B_A = [int(x) for x in b if x not in a]
giao = [int(x) for x in a if x in b]

print(*sorted(giao))
print(*sorted(A_B))
print(*sorted(B_A))